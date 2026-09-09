# -*- coding: utf-8 -*-
"""Build the dependency-free TrainerLectura single-file application."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from bank import E


ROOT = Path(__file__).resolve().parent
ALLOWED_SECONDS = {45, 60, 75, 95, 120}
REQUIRED_FIELDS = {
    "id", "passage_id", "skill", "group", "topic", "stars",
    "target_seconds", "stimulus_kind", "text", "question", "options",
    "correct_option_id", "evidence", "trap", "rule", "method",
    "mirror_tags", "review_status",
}


def validate_bank(items: list[dict[str, Any]]) -> dict[str, int]:
    """Fail the build when the public bank cannot support the learning product."""
    errors: list[str] = []
    if len(items) < 300:
        errors.append(f"bank requires >=300 exercises; found {len(items)}")

    ids = [item.get("id") for item in items]
    if len(set(ids)) != len(ids):
        errors.append("exercise IDs are not unique")

    for idx, item in enumerate(items, 1):
        missing = sorted(REQUIRED_FIELDS - item.keys())
        label = item.get("id", f"row-{idx}")
        if missing:
            errors.append(f"{label}: missing {', '.join(missing)}")
            continue
        options = item["options"]
        option_ids = [option.get("id") for option in options]
        option_texts = [str(option.get("text", "")).strip() for option in options]
        if len(options) != 4 or len(set(option_ids)) != 4 or len(set(option_texts)) != 4:
            errors.append(f"{label}: requires four unique options with unique IDs")
        if option_ids.count(item["correct_option_id"]) != 1:
            errors.append(f"{label}: correct_option_id must match exactly one option")
        if not 1 <= item["stars"] <= 5:
            errors.append(f"{label}: stars must be 1..5")
        if item["target_seconds"] not in ALLOWED_SECONDS:
            errors.append(f"{label}: unsupported target_seconds")
        if item["stimulus_kind"] not in {"text", "dialogue", "data", "visual"}:
            errors.append(f"{label}: unsupported stimulus_kind")
        for field in ("text", "question", "evidence", "trap", "rule", "method"):
            if not str(item[field]).strip():
                errors.append(f"{label}: {field} is empty")
        for option in options:
            if not str(option.get("explanation", "")).strip() or not str(option.get("trap", "")).strip():
                errors.append(f"{label}: every option needs explanation and trap")

    topic_count = len({item.get("topic") for item in items})
    skill_count = len({item.get("skill") for item in items})
    if topic_count < 12:
        errors.append(f"bank requires >=12 topics; found {topic_count}")
    if skill_count < 14:
        errors.append(f"bank requires >=14 skills; found {skill_count}")
    if errors:
        preview = "\n - ".join(errors[:30])
        suffix = f"\n ... and {len(errors) - 30} more" if len(errors) > 30 else ""
        raise ValueError(f"Bank validation failed:\n - {preview}{suffix}")
    return {"exercises": len(items), "topics": topic_count, "skills": skill_count}


def build() -> Path:
    metrics = validate_bank(E)
    template = (ROOT / "app.template.html").read_text(encoding="utf-8")
    css = (ROOT / "app.css").read_text(encoding="utf-8")
    backend_js = (ROOT / "backend.js").read_text(encoding="utf-8")
    js = (ROOT / "app.js").read_text(encoding="utf-8")
    payload = json.dumps(E, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = (
        template.replace("__CSS__", css)
        .replace("__BANK__", payload)
        .replace("__BACKEND_JS__", backend_js)
        .replace("__APP_JS__", js)
    )
    required_markers = [
        "Ingresar a mi progreso", "Misión diaria", "Repaso inteligente",
        "Simulacro", "Historial", "tl_reading_v2", "tl_pucp_v1",
        "aria-label=\"Cerrar entrenamiento\"", "@media (max-width: 375px)",
        "assets/trainerlectura-mark.svg", "assets/aecodito.webp",
        "trainer-coach", "trainer-ingest-md", "tl_user_state",
        "signInWithPassword", "approved_runtime", "preprocessed_by_ai",
        "Ritmo de respuesta", "Aciertos en meta",
        "prefers-reduced-motion", "TIP_CATALOG",
    ]
    missing = [marker for marker in required_markers if marker not in html]
    if missing:
        raise ValueError(f"Static smoke check failed; missing markers: {missing}")
    output = ROOT / "index.html"
    output.write_text(html, encoding="utf-8", newline="\n")
    size_kb = round(output.stat().st_size / 1024)
    print(
        f"OK -> {output.name} | {metrics['exercises']} exercises | "
        f"{metrics['topics']} topics | {metrics['skills']} skills | {size_kb} KB"
    )
    return output


if __name__ == "__main__":
    build()
