"""
Memory flush agent — извлекает важные знания из контекста сессии.

Запускается как фоновый процесс из session-end.py или pre-compact.py.
Читает контекст диалога из .md-файла, использует Claude Agent SDK
для определения что стоит сохранить, и добавляет в дневной лог.

Usage:
    uv run python flush.py <context_file.md> <session_id>
"""

from __future__ import annotations

import os
os.environ["CLAUDE_INVOKED_BY"] = "memory_flush"

import asyncio
import json
import logging
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAILY_DIR = ROOT / "daily"
SCRIPTS_DIR = ROOT / "scripts"
STATE_FILE = SCRIPTS_DIR / "last-flush.json"
LOG_FILE = SCRIPTS_DIR / "flush.log"

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


def load_flush_state() -> dict:
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {}


def save_flush_state(state: dict) -> None:
    STATE_FILE.write_text(json.dumps(state), encoding="utf-8")


def append_to_daily_log(content: str, section: str = "Сессия") -> None:
    today = datetime.now(timezone.utc).astimezone()
    log_path = DAILY_DIR / f"{today.strftime('%Y-%m-%d')}.md"

    if not log_path.exists():
        DAILY_DIR.mkdir(parents=True, exist_ok=True)
        log_path.write_text(
            f"# Daily Log: {today.strftime('%Y-%m-%d')}\n\n",
            encoding="utf-8",
        )

    time_str = today.strftime("%H:%M")
    entry = f"### {section} ({time_str})\n\n{content}\n\n"

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(entry)


async def run_flush(context: str) -> str:
    from claude_agent_sdk import (
        AssistantMessage,
        ClaudeAgentOptions,
        ResultMessage,
        TextBlock,
        query,
    )

    prompt = f"""Прочитай контекст диалога ниже и сохрани всё важное в дневной лог.
НЕ используй инструменты — только текстовый ответ на русском языке.

Формат ответа — структурированная запись с такими секциями:

**Контекст:** [одна строка — над чем работал пользователь]

**Ключевые обмены:**
- [важные вопросы и ответы, решения проблем]

**Принятые решения:**
- [архитектурные, технические, продуктовые решения с обоснованием]

**Уроки и инсайты:**
- [паттерны, антипаттерны, неочевидные находки]

**Задачи/продолжение:**
- [что осталось, follow-up действия, TODO]

**Новые проекты/инструменты/паттерны:**
- [упоминания новых проектов, технологий, подходов которые стоит занести в вики]

Пропускай:
- рутинные вызовы инструментов и чтение файлов
- тривиальные уточнения
- очевидный контент без ценности

Включай только секции с реальным содержимым.
Если ничего не стоит сохранять — ответь ровно: FLUSH_OK

## Контекст диалога

{context}"""

    response = ""

    try:
        async for message in query(
            prompt=prompt,
            options=ClaudeAgentOptions(
                cwd=str(ROOT),
                allowed_tools=[],
                max_turns=2,
            ),
        ):
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        response += block.text
            elif isinstance(message, ResultMessage):
                pass
    except Exception as e:
        import traceback
        logging.error("Ошибка Agent SDK: %s\n%s", e, traceback.format_exc())
        response = f"FLUSH_ERROR: {type(e).__name__}: {e}"

    return response


COMPILE_AFTER_HOUR = 18


def maybe_trigger_compilation() -> None:
    import subprocess as _sp

    now = datetime.now(timezone.utc).astimezone()
    if now.hour < COMPILE_AFTER_HOUR:
        return

    today_log = f"{now.strftime('%Y-%m-%d')}.md"
    compile_state_file = SCRIPTS_DIR / "state.json"
    if compile_state_file.exists():
        try:
            compile_state = json.loads(compile_state_file.read_text(encoding="utf-8"))
            ingested = compile_state.get("ingested", {})
            if today_log in ingested:
                from hashlib import sha256
                log_path = DAILY_DIR / today_log
                if log_path.exists():
                    current_hash = sha256(log_path.read_bytes()).hexdigest()[:16]
                    if ingested[today_log].get("hash") == current_hash:
                        return
        except (json.JSONDecodeError, OSError):
            pass

    compile_script = SCRIPTS_DIR / "compile.py"
    if not compile_script.exists():
        return

    logging.info("Автокомпиляция запущена (после %d:00)", COMPILE_AFTER_HOUR)

    venv_python = ROOT / ".venv" / "Scripts" / "python.exe"
    python_exe = str(venv_python) if venv_python.exists() else "python"
    cmd = [python_exe, str(compile_script)]

    kwargs: dict = {}
    if sys.platform == "win32":
        kwargs["creationflags"] = _sp.CREATE_NEW_PROCESS_GROUP | _sp.DETACHED_PROCESS
    else:
        kwargs["start_new_session"] = True

    try:
        log_handle = open(str(SCRIPTS_DIR / "compile.log"), "a")
        _sp.Popen(cmd, stdout=log_handle, stderr=_sp.STDOUT, cwd=str(ROOT), **kwargs)
    except Exception as e:
        logging.error("Ошибка запуска compile.py: %s", e)


def main():
    if len(sys.argv) < 3:
        logging.error("Usage: %s <context_file.md> <session_id>", sys.argv[0])
        sys.exit(1)

    context_file = Path(sys.argv[1])
    session_id = sys.argv[2]

    logging.info("flush.py запущен: session=%s, context=%s", session_id, context_file)

    if not context_file.exists():
        logging.error("Файл контекста не найден: %s", context_file)
        return

    state = load_flush_state()
    if (
        state.get("session_id") == session_id
        and time.time() - state.get("timestamp", 0) < 60
    ):
        logging.info("Пропуск дублирующего flush: session=%s", session_id)
        context_file.unlink(missing_ok=True)
        return

    context = context_file.read_text(encoding="utf-8").strip()
    if not context:
        logging.info("Файл контекста пустой, пропуск")
        context_file.unlink(missing_ok=True)
        return

    logging.info("Обработка session=%s: %d символов", session_id, len(context))

    response = asyncio.run(run_flush(context))

    if "FLUSH_OK" in response:
        logging.info("Результат: FLUSH_OK")
        append_to_daily_log("FLUSH_OK — ничего важного в этой сессии", "Memory Flush")
    elif "FLUSH_ERROR" in response:
        logging.error("Результат: %s", response)
        append_to_daily_log(response, "Memory Flush")
    else:
        logging.info("Результат: сохранено в daily log (%d симв)", len(response))
        append_to_daily_log(response, "Сессия")

    save_flush_state({"session_id": session_id, "timestamp": time.time()})

    context_file.unlink(missing_ok=True)

    maybe_trigger_compilation()

    logging.info("Flush завершён: session=%s", session_id)


if __name__ == "__main__":
    main()
