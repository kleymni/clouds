"""Пути и константы для системы Карпати."""

from pathlib import Path
from datetime import datetime, timezone

ROOT_DIR = Path(__file__).resolve().parent.parent

# Входящие данные (сессионные логи)
DAILY_DIR = ROOT_DIR / "daily"

# Вики-структура
WIKI_DIR = ROOT_DIR / "wiki"
PROJECTS_DIR = WIKI_DIR / "projects"
TOOLS_DIR = WIKI_DIR / "tools"
PATTERNS_DIR = WIKI_DIR / "patterns"
CONCEPTS_DIR = WIKI_DIR / "concepts"

# Корневые файлы
INDEX_FILE = ROOT_DIR / "index.md"
LOG_FILE = ROOT_DIR / "log.md"
CLAUDE_MD_FILE = ROOT_DIR / "CLAUDE.md"

# Служебные файлы
SCRIPTS_DIR = ROOT_DIR / "scripts"
STATE_FILE = SCRIPTS_DIR / "state.json"


def now_iso() -> str:
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def today_iso() -> str:
    return datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d")
