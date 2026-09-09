#!/usr/bin/env python3
"""Summarize question patterns in a locally extracted academy source index."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


PATTERNS = {
    "tesis_postura": r"tesis|postura|idea principal|idea central|principalmente",
    "argumento": r"argumento|sustenta|fundamenta|raz[oó]n principal",
    "sintesis": r"s[ií]ntesis|resume mejor|resumen",
    "afirmacion": r"afirmaci[oó]n|es correcto afirmar|de acuerdo con el texto",
    "parafrasis": r"par[aá]frasis|parafrasea|equivale a|quiere decir",
    "inferencia": r"infiere|inferencia|se colige|se deduce|se desprende",
    "fortalecer": r"refuerza|fortalece|apoya mejor",
    "debilitar": r"debilita|refuta|contradice mejor",
    "titulo": r"t[ií]tulo|subt[ií]tulo",
    "tono_intencion": r"tono|intenci[oó]n|prop[oó]sito",
    "continuador": r"continuar[ií]a|continuaci[oó]n|continuador",
    "analogia": r"an[aá]loga|semejante|situaci[oó]n similar",
    "destinatario": r"destinatario|dirigido a|publicar[ií]a|aparecer[ií]a",
    "dialogo": r"coinciden|divergen|discrepan|ambos autores|ambos textos",
    "imagen": r"imagen|viñeta|gr[aá]fico|infograf[ií]a",
}


def compact(value: str, limit: int = 180) -> str:
    value = re.sub(r"\s+", " ", value).strip()
    return value if len(value) <= limit else value[: limit - 1] + "…"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("index", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    payload = json.loads(args.index.read_text(encoding="utf-8"))
    counts: Counter[str] = Counter()
    examples: dict[str, list[str]] = defaultdict(list)
    source_hits: dict[str, Counter[str]] = defaultdict(Counter)

    for chunk in payload["chunks"]:
        lines = [line.strip() for line in chunk["text"].splitlines() if line.strip()]
        for line in lines:
            folded = line.lower()
            for label, pattern in PATTERNS.items():
                if re.search(pattern, folded, flags=re.IGNORECASE):
                    counts[label] += 1
                    source_hits[chunk["source"]][label] += 1
                    if len(examples[label]) < 6:
                        examples[label].append(compact(line))

    total = sum(counts.values())
    report = {
        "matched_pattern_mentions": total,
        "patterns": [
            {
                "type": label,
                "mentions": counts[label],
                "share": round(counts[label] / total, 4) if total else 0,
                "examples": examples[label],
            }
            for label in sorted(PATTERNS, key=lambda key: (-counts[key], key))
        ],
        "sources": {
            source: dict(counter.most_common()) for source, counter in source_hits.items()
        },
    }
    serialized = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
    print(serialized)


if __name__ == "__main__":
    main()
