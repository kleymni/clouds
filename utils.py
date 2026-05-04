"""Утилиты для работы с вики-структурой Карпати."""

import hashlib
import json
import re
from pathlib import Path

from config import (
    PROJECTS_DIR,
    TOOLS_DIR,
    PATTERNS_DIR,
    CONCEPTS_DIR,
    DAILY_DIR,
    INDEX_FILE,
    LOG_FILE,
    WIKI_DIR,
    STATE_FILE,
)


def load_state() -> dict:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {"ingested": {}, "total_cost": 0.0}


def save_state(state: dict) -> None:
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def read_wiki_index() -> str:
    if INDEX_FILE.exists():
        return INDEX_FILE.read_text(encoding="utf-8")
    return "# Index\n\n## Проекты\n\n| Страница | Статус | Описание |\n|----------|--------|----------|\n| _(пусто)_ | | |\n\n## Инструменты\n\n| Страница | Категория | Описание |\n|----------|-----------|----------|\n| _(пусто)_ | | |\n\n## Паттерны\n\n| Страница | Теги | Описание |\n|----------|------|----------|\n| _(пусто)_ | | |\n\n## Концепции\n\n| Страница | Теги | Описание |\n|----------|------|----------|\n| _(пусто)_ | | |"


def list_wiki_articles() -> list[Path]:
    articles = []
    for subdir in [PROJECTS_DIR, TOOLS_DIR, PATTERNS_DIR, CONCEPTS_DIR]:
        if subdir.exists():
            articles.extend(sorted(subdir.glob("*.md")))
    return articles


def list_raw_files() -> list[Path]:
    if not DAILY_DIR.exists():
        return []
    return sorted(DAILY_DIR.glob("*.md"))


def read_all_wiki_content() -> str:
    parts = [f"## INDEX\n\n{read_wiki_index()}"]
    for article_path in list_wiki_articles():
        rel = article_path.relative_to(WIKI_DIR)
        content = article_path.read_text(encoding="utf-8")
        parts.append(f"## wiki/{rel}\n\n{content}")
    return "\n\n---\n\n".join(parts)
