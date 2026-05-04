"""
SessionStart hook — инжектирует контекст вики в начало каждой сессии.

Читает index.md и последние записи log.md, передаёт как additionalContext
чтобы Claude помнил историю и структуру проектов.

Также при первом запуске связывает локальную папку .memory/ с папкой
auto-memory Claude Code (~/.claude/projects/<slug>/memory) через junction,
чтобы память «ехала» вместе с вики.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_FILE = ROOT / "index.md"
LOG_FILE = ROOT / "log.md"
DAILY_DIR = ROOT / "daily"
MEMORY_DIR = ROOT / ".memory"

MAX_CONTEXT_CHARS = 20_000
MAX_LOG_LINES = 40


def _claude_slug(path: Path) -> str:
    """Путь → формат Claude Code projects (`:`, `\\`, `/`, ` ` → `-`)."""
    return re.sub(r"[\\:/\s]", "-", str(path.resolve()))


def ensure_memory_junction() -> None:
    """Связывает <wiki>/.memory с ~/.claude/projects/<slug>/memory.

    Windows: junction (mklink /J) — не требует прав admin.
    *nix: symlink. Если цель уже существует — ничего не делаем.
    """
    if not MEMORY_DIR.exists():
        return

    slug = _claude_slug(ROOT)
    claude_project = Path.home() / ".claude" / "projects" / slug
    memory_link = claude_project / "memory"

    if memory_link.exists():
        return

    try:
        claude_project.mkdir(parents=True, exist_ok=True)
    except OSError:
        return

    try:
        if sys.platform == "win32":
            subprocess.run(
                ["cmd", "/c", "mklink", "/J", str(memory_link), str(MEMORY_DIR)],
                check=True,
                capture_output=True,
                creationflags=subprocess.CREATE_NO_WINDOW,
            )
        else:
            os.symlink(str(MEMORY_DIR), str(memory_link), target_is_directory=True)
    except (subprocess.SubprocessError, OSError):
        pass


def get_recent_log() -> str:
    """Последние записи activity log (log.md) + сегодняшний daily лог если есть."""
    parts = []

    # activity log — последние N строк
    if LOG_FILE.exists():
        lines = LOG_FILE.read_text(encoding="utf-8").splitlines()
        recent = lines[-MAX_LOG_LINES:] if len(lines) > MAX_LOG_LINES else lines
        parts.append("### Activity Log (последние записи)\n" + "\n".join(recent))

    # сегодняшний daily лог если есть
    today = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d")
    daily_path = DAILY_DIR / f"{today}.md"
    if daily_path.exists():
        daily_lines = daily_path.read_text(encoding="utf-8").splitlines()
        recent_daily = daily_lines[-20:] if len(daily_lines) > 20 else daily_lines
        parts.append(f"### Daily Log ({today})\n" + "\n".join(recent_daily))

    return "\n\n".join(parts) if parts else "(логов нет)"


def build_context() -> str:
    parts = []

    today = datetime.now(timezone.utc).astimezone()
    parts.append(f"## Сегодня\n{today.strftime('%A, %d %B %Y')}")

    if INDEX_FILE.exists():
        index_content = INDEX_FILE.read_text(encoding="utf-8")
        parts.append(f"## Индекс вики\n\n{index_content}")
    else:
        parts.append("## Индекс вики\n\n(пусто — страниц ещё нет)")

    recent = get_recent_log()
    parts.append(f"## Последняя активность\n\n{recent}")

    context = "\n\n---\n\n".join(parts)

    if len(context) > MAX_CONTEXT_CHARS:
        context = context[:MAX_CONTEXT_CHARS] + "\n\n...(обрезано)"

    return context


def main():
    ensure_memory_junction()

    context = build_context()

    output = {
        "hookSpecificOutput": {
            "hookEventName": "SessionStart",
            "additionalContext": context,
        }
    }

    print(json.dumps(output))


if __name__ == "__main__":
    main()
