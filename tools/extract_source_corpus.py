#!/usr/bin/env python3
"""Extract and vectorize the private academy source pack for local analysis.

The generated index is intentionally local-only. It is used to map question
patterns, vocabulary, and source coverage without publishing the academy files.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import unicodedata
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

import pdfplumber
STOPWORDS = {
    "a", "al", "algo", "ante", "como", "con", "contra", "cual", "cuando",
    "de", "del", "desde", "donde", "dos", "el", "ella", "ellos", "en",
    "entre", "era", "es", "esa", "ese", "esta", "este", "esto", "fue",
    "ha", "hacia", "hasta", "hay", "la", "las", "le", "les", "lo", "los",
    "mas", "muy", "no", "nos", "o", "para", "pero", "por", "porque", "que",
    "se", "segun", "ser", "si", "sin", "sobre", "son", "su", "sus", "tambien",
    "tiene", "todo", "un", "una", "uno", "y", "ya",
}


def normalize(text: str) -> str:
    text = text.replace("\u00a0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def fold(text: str) -> str:
    value = unicodedata.normalize("NFKD", text.lower())
    return "".join(char for char in value if not unicodedata.combining(char))


def tokens(text: str) -> list[str]:
    found = re.findall(r"[a-záéíóúñü]{3,}", text.lower())
    return [fold(token) for token in found if fold(token) not in STOPWORDS]


def extract_docx(path: Path) -> list[dict]:
    namespace = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
    paragraph_tag = f"{{{namespace}}}p"
    text_tag = f"{{{namespace}}}t"
    tab_tag = f"{{{namespace}}}tab"
    break_tag = f"{{{namespace}}}br"
    allowed = re.compile(
        r"^word/(document|header\d*|footer\d*|footnotes|endnotes)\.xml$"
    )
    blocks: list[dict] = []

    with zipfile.ZipFile(path) as archive:
        part_names = [name for name in archive.namelist() if allowed.match(name)]
        part_names.sort(key=lambda name: (name != "word/document.xml", name))
        for part_name in part_names:
            root = ElementTree.fromstring(archive.read(part_name))
            paragraph_number = 0
            for paragraph in root.iter(paragraph_tag):
                # Text boxes can contain nested Word paragraphs. Read only the leaf
                # paragraph to avoid counting the same text twice.
                if any(child is not paragraph for child in paragraph.iter(paragraph_tag)):
                    continue
                paragraph_number += 1
                pieces: list[str] = []
                for node in paragraph.iter():
                    if node.tag == text_tag and node.text:
                        pieces.append(node.text)
                    elif node.tag == tab_tag:
                        pieces.append("\t")
                    elif node.tag == break_tag:
                        pieces.append("\n")
                value = normalize("".join(pieces))
                if value:
                    blocks.append(
                        {
                            "locator": f"{Path(part_name).name}:p-{paragraph_number}",
                            "text": value,
                        }
                    )
    return blocks


def extract_pdf(path: Path) -> list[dict]:
    blocks: list[dict] = []
    with pdfplumber.open(path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            text = normalize(page.extract_text() or "")
            if text:
                blocks.append({"locator": f"page-{page_number}", "text": text})
    return blocks


def inspect_docx_media(path: Path) -> list[dict]:
    media: list[dict] = []
    with zipfile.ZipFile(path) as archive:
        for name in sorted(archive.namelist()):
            if not name.startswith("word/media/") or name.endswith("/"):
                continue
            data = archive.read(name)
            media.append(
                {
                    "name": Path(name).name,
                    "bytes": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                }
            )
    return media


def chunk_blocks(blocks: list[dict], minimum: int = 260, maximum: int = 1_200) -> list[dict]:
    chunks: list[dict] = []
    buffer: list[str] = []
    locators: list[str] = []
    length = 0

    def flush() -> None:
        nonlocal buffer, locators, length
        text = normalize("\n".join(buffer))
        if text:
            chunks.append({"locators": list(locators), "text": text})
        buffer = []
        locators = []
        length = 0

    for block in blocks:
        value = block["text"]
        if buffer and length + len(value) > maximum and length >= minimum:
            flush()
        buffer.append(value)
        locators.append(block["locator"])
        length += len(value) + 1
    flush()
    return chunks


def build_vectors(chunks: list[dict], vocabulary_size: int = 768) -> tuple[list[str], list[dict]]:
    tokenized = [tokens(chunk["text"]) for chunk in chunks]
    document_frequency: Counter[str] = Counter()
    corpus_frequency: Counter[str] = Counter()
    for terms in tokenized:
        document_frequency.update(set(terms))
        corpus_frequency.update(terms)

    vocabulary = [
        term
        for term, _ in sorted(
            corpus_frequency.items(), key=lambda item: (-item[1], item[0])
        )[:vocabulary_size]
    ]
    positions = {term: index for index, term in enumerate(vocabulary)}
    total_documents = max(1, len(chunks))
    vectors: list[dict] = []

    for terms in tokenized:
        counts = Counter(term for term in terms if term in positions)
        weighted: list[tuple[int, float]] = []
        for term, count in counts.items():
            tf = 1.0 + math.log(count)
            idf = math.log((1 + total_documents) / (1 + document_frequency[term])) + 1.0
            weighted.append((positions[term], tf * idf))
        magnitude = math.sqrt(sum(value * value for _, value in weighted)) or 1.0
        vectors.append(
            {
                "indices": [index for index, _ in weighted],
                "values": [round(value / magnitude, 6) for _, value in weighted],
            }
        )
    return vocabulary, vectors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    source_dir = args.source_dir.resolve()
    paths = sorted(
        path for path in source_dir.rglob("*") if path.suffix.lower() in {".docx", ".pdf"}
    )
    documents: list[dict] = []
    all_chunks: list[dict] = []
    seen_hashes: dict[str, str] = {}

    for path in paths:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        duplicate_of = seen_hashes.get(digest)
        seen_hashes.setdefault(digest, path.name)
        is_docx = path.suffix.lower() == ".docx"
        blocks = extract_docx(path) if is_docx else extract_pdf(path)
        media = inspect_docx_media(path) if is_docx else []
        chunks = [] if duplicate_of else chunk_blocks(blocks)
        document = {
            "name": path.name,
            "kind": path.suffix.lower().lstrip("."),
            "sha256": digest,
            "duplicate_of": duplicate_of,
            "block_count": len(blocks),
            "character_count": sum(len(block["text"]) for block in blocks),
            "chunk_count": len(chunks),
            "media_count": len(media),
            "media": media,
        }
        documents.append(document)
        for index, chunk in enumerate(chunks, start=1):
            all_chunks.append(
                {
                    "id": f"src-{len(all_chunks) + 1:04d}",
                    "source": path.name,
                    "chunk": index,
                    **chunk,
                }
            )

    vocabulary, vectors = build_vectors(all_chunks)
    for chunk, vector in zip(all_chunks, vectors, strict=True):
        chunk["vector"] = vector
        chunk["keywords"] = [
            term for term, _ in Counter(tokens(chunk["text"])).most_common(12)
        ]

    payload = {
        "schema": "trainer-lectura-source-index-v1",
        "source_directory": str(source_dir),
        "documents": documents,
        "stats": {
            "files": len(documents),
            "unique_files": sum(not item["duplicate_of"] for item in documents),
            "chunks": len(all_chunks),
            "characters": sum(item["character_count"] for item in documents if not item["duplicate_of"]),
            "vocabulary_size": len(vocabulary),
        },
        "vocabulary": vocabulary,
        "chunks": all_chunks,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(payload["stats"], ensure_ascii=False))
    for document in documents:
        print(
            f"{document['kind']:4} {document['block_count']:4} blocks "
            f"{document['character_count']:7} chars {document['chunk_count']:3} chunks "
            f"{document['media_count']:3} media {document['name']}"
            + (f" [duplicate of {document['duplicate_of']}]" if document["duplicate_of"] else "")
        )


if __name__ == "__main__":
    main()
