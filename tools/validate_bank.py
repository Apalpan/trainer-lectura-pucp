#!/usr/bin/env python3
"""Structural and diversity gate for the public TrainerLectura bank."""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


SKILLS = {
    "Tesis o postura",
    "Argumento central",
    "Sintesis argumentativa",
    "Inferencia",
    "Parafrasis",
    "Reforzamiento",
    "Debilitamiento o refutacion",
    "Tono e intencion",
    "Titulo o subtitulo",
    "Continuador",
    "Situacion analoga",
    "Destinatario o contexto",
    "Coincidencia o divergencia",
    "Analisis visual",
}

TOPICS = {
    "Sociedad",
    "Ciudadania",
    "Ciencia",
    "Salud",
    "Tecnologia",
    "Ambiente",
    "Historia",
    "Cultura",
    "Literatura",
    "Educacion",
    "Economia",
    "Etica",
}

TARGET_BY_STARS = {1: 45, 2: 60, 3: 75, 4: 95, 5: 120}

LOW_QUALITY_PATTERNS = {
    "broken negation": r"\bnunca ocurre\b",
    "generic ignore distractor": r"\bla [uú]nica soluci[oó]n es ignorar\b",
    "generic accepted distractor": r"\bla propuesta ya fue aceptada sin necesidad\b",
    "generic observation scaffold": r"\bla observaci[oó]n lleva a sostener que\b",
    "generic correctness explanation": r"\bse ajusta a la evidencia del caso y responde exactamente\b",
    "generic rejection explanation": r"\bel est[ií]mulo no autoriza esa lectura\b",
}


def folded(value: str) -> str:
    value = unicodedata.normalize("NFKD", value.lower())
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.sub(r"[^a-z0-9]+", " ", value).strip()


def shingles(value: str) -> set[str]:
    words = folded(value).split()
    return {" ".join(words[index : index + 3]) for index in range(max(0, len(words) - 2))}


def jaccard(left: set[str], right: set[str]) -> float:
    if not left or not right:
        return 0.0
    return len(left & right) / len(left | right)


def load_bank(repo: Path) -> list[dict]:
    sys.path.insert(0, str(repo))
    try:
        from bank import E  # type: ignore
    finally:
        sys.path.pop(0)
    return E


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", type=Path, nargs="?", default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    bank = load_bank(repo)
    errors: list[str] = []
    warnings: list[str] = []
    ids: list[str] = []
    question_keys: list[str] = []
    item_keys: list[str] = []
    skill_counts: Counter[str] = Counter()
    topic_counts: Counter[str] = Counter()
    answer_counts: Counter[str] = Counter()
    passage_counts: Counter[str] = Counter()
    low_quality_hits: dict[str, list[str]] = defaultdict(list)
    passage_openings: Counter[str] = Counter()

    if len(bank) < 300:
        errors.append(f"bank has {len(bank)} exercises; expected at least 300")

    required_text = ("id", "passage_id", "skill", "group", "topic", "text", "question", "evidence", "trap", "rule", "method")
    for index, item in enumerate(bank, start=1):
        label = item.get("id") or f"item-{index}"
        for field in required_text:
            if not isinstance(item.get(field), str) or not item[field].strip():
                errors.append(f"{label}: missing non-empty {field}")
        if item.get("skill") not in SKILLS:
            errors.append(f"{label}: unknown skill {item.get('skill')!r}")
        if item.get("topic") not in TOPICS:
            errors.append(f"{label}: unknown topic {item.get('topic')!r}")
        stars = item.get("stars")
        if stars not in TARGET_BY_STARS:
            errors.append(f"{label}: stars must be 1..5")
        elif item.get("target_seconds") != TARGET_BY_STARS[stars]:
            errors.append(
                f"{label}: target {item.get('target_seconds')} does not match {stars} stars"
            )
        options = item.get("options")
        if not isinstance(options, list) or len(options) != 4:
            errors.append(f"{label}: expected four options")
            options = []
        option_ids: list[str] = []
        option_texts: list[str] = []
        for option in options:
            if not isinstance(option, dict):
                errors.append(f"{label}: option is not an object")
                continue
            for field in ("id", "text", "explanation", "trap"):
                if not isinstance(option.get(field), str) or not option[field].strip():
                    errors.append(f"{label}: option missing {field}")
            option_ids.append(option.get("id", ""))
            option_texts.append(folded(option.get("text", "")))
        if len(set(option_ids)) != len(option_ids):
            errors.append(f"{label}: duplicate option IDs")
        if len(set(option_texts)) != len(option_texts):
            errors.append(f"{label}: duplicate option texts")
        correct = item.get("correct_option_id")
        if correct not in option_ids:
            errors.append(f"{label}: correct option {correct!r} is absent")
        if not str(item.get("passage_id", "")).startswith("legacy-") and options:
            distractor_traps = {
                option.get("trap", "").strip()
                for option in options
                if option.get("id") != correct
            }
            if len(distractor_traps) < 2:
                errors.append(f"{label}: distractors need at least two distinct trap diagnoses")
        if "�" in json.dumps(item, ensure_ascii=False):
            errors.append(f"{label}: replacement character found")
        if len(item.get("text", "")) < 180:
            warnings.append(f"{label}: short stimulus ({len(item.get('text', ''))} chars)")
        if len(item.get("evidence", "")) < 25:
            warnings.append(f"{label}: evidence is unusually short")
        if not isinstance(item.get("mirror_tags"), list) or len(item["mirror_tags"]) < 2:
            errors.append(f"{label}: at least two mirror_tags required")

        if not str(item.get("passage_id", "")).startswith("legacy-"):
            stimulus = item.get("text", "")
            quoted_evidence = re.findall(r"«([^»]{18,})»", item.get("evidence", ""))
            for quote in quoted_evidence:
                if folded(quote) not in folded(stimulus):
                    errors.append(f"{label}: quoted evidence is absent from the stimulus: {quote[:55]!r}")
            sentences = [folded(value) for value in re.split(r"(?<=[.!?])\s+", stimulus)]
            repeated_sentences = [
                sentence for sentence, count in Counter(sentences).items()
                if len(sentence) >= 55 and count > 1
            ]
            if repeated_sentences:
                errors.append(f"{label}: repeats a full sentence inside the stimulus")

        visual = item.get("visual")
        if item.get("skill") == "Analisis visual" and isinstance(visual, dict):
            labels = visual.get("labels")
            values = visual.get("values")
            if isinstance(labels, list) and isinstance(values, list) and labels and len(labels) == len(values):
                maximum_index = max(range(len(values)), key=lambda position: values[position])
                correct_text = next(
                    (option.get("text", "") for option in options if option.get("id") == correct),
                    "",
                )
                if folded(str(labels[maximum_index])) not in folded(correct_text) or str(values[maximum_index]) not in correct_text:
                    errors.append(f"{label}: visual answer does not identify the actual maximum")

        ids.append(item.get("id", ""))
        skill_counts[item.get("skill", "")] += 1
        topic_counts[item.get("topic", "")] += 1
        answer_counts[str(correct)] += 1
        passage_counts[item.get("passage_id", "")] += 1
        question_keys.append(folded(item.get("question", "")))
        item_keys.append(folded(item.get("text", "") + " " + item.get("question", "")))
        full_item_text = " ".join(
            [item.get("text", ""), item.get("question", ""), item.get("evidence", "")]
            + [
                f"{option.get('text', '')} {option.get('explanation', '')}"
                for option in options
                if isinstance(option, dict)
            ]
        )
        for issue, pattern in LOW_QUALITY_PATTERNS.items():
            if re.search(pattern, full_item_text, flags=re.IGNORECASE):
                low_quality_hits[issue].append(label)
        opening = " ".join(folded(item.get("text", "")).split()[:9])
        if opening:
            passage_openings[opening] += 1

    for value, count in Counter(ids).items():
        if count > 1:
            errors.append(f"duplicate exercise ID {value!r} ({count})")
    for value, count in Counter(question_keys).items():
        if value and count > 3:
            warnings.append(f"question wording repeated {count} times: {value[:90]}")
    for value, count in Counter(item_keys).items():
        if value and count > 1:
            errors.append(f"duplicate stimulus+question ({count}): {value[:90]}")
    if set(skill_counts) != SKILLS:
        errors.append(f"skill coverage mismatch: {sorted(set(skill_counts) ^ SKILLS)}")
    if set(topic_counts) != TOPICS:
        errors.append(f"topic coverage mismatch: {sorted(set(topic_counts) ^ TOPICS)}")
    if len(passage_counts) < 100:
        errors.append(f"only {len(passage_counts)} distinct passages; expected at least 100")
    if passage_counts and max(passage_counts.values()) > 3:
        errors.append("a passage is reused by more than three questions")
    if answer_counts and max(answer_counts.values()) - min(answer_counts.values()) > 2:
        errors.append(f"correct option positions are imbalanced: {dict(answer_counts)}")
    star_levels = {item.get("stars") for item in bank}
    if star_levels != set(TARGET_BY_STARS):
        errors.append(f"star coverage mismatch: found {sorted(star_levels)}")
    for issue, labels in low_quality_hits.items():
        if labels:
            errors.append(f"{issue}: {len(labels)} exercises ({', '.join(labels[:8])})")
    repeated_openings = {
        opening: count for opening, count in passage_openings.items() if count > 4
    }
    if repeated_openings:
        warnings.append(
            f"{len(repeated_openings)} stimulus openings repeat more than four times"
        )

    passage_text: dict[str, str] = {}
    for item in bank:
        passage_text.setdefault(item["passage_id"], item["text"])
    passage_vectors = {key: shingles(value) for key, value in passage_text.items()}
    near_duplicates: list[dict] = []
    passage_ids = sorted(passage_vectors)
    for left_index, left_id in enumerate(passage_ids):
        for right_id in passage_ids[left_index + 1 :]:
            score = jaccard(passage_vectors[left_id], passage_vectors[right_id])
            if score >= 0.82:
                near_duplicates.append({"left": left_id, "right": right_id, "score": round(score, 3)})
    if near_duplicates:
        warnings.append(f"{len(near_duplicates)} near-duplicate passage pairs at Jaccard >= 0.82")

    result = {
        "status": "pass" if not errors else "fail",
        "exercise_count": len(bank),
        "passage_count": len(passage_counts),
        "skills": dict(skill_counts.most_common()),
        "topics": dict(topic_counts.most_common()),
        "correct_options": dict(answer_counts),
        "stars": dict(Counter(str(item.get("stars")) for item in bank)),
        "stimulus_kinds": dict(Counter(item.get("stimulus_kind", "") for item in bank)),
        "near_duplicates": near_duplicates[:40],
        "repeated_openings": dict(
            sorted(repeated_openings.items(), key=lambda item: (-item[1], item[0]))[:30]
        ),
        "low_quality_hits": {key: value for key, value in low_quality_hits.items()},
        "errors": errors,
        "warnings": warnings,
    }
    serialized = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized, encoding="utf-8")
    print(serialized)
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
