"""
Компилятор дневных логов в вики-страницы Карпати.

Читает daily/*.md (источник) и создаёт/обновляет страницы в wiki/
(проекты, инструменты, паттерны, концепции) следуя схеме CLAUDE.md.

Usage:
    uv run python compile.py                      # только новые/изменённые
    uv run python compile.py --all                # перекомпилировать всё
    uv run python compile.py --file daily/2026-04-18.md
    uv run python compile.py --dry-run
"""

from __future__ import annotations

import argparse
import asyncio
import sys
from pathlib import Path

from config import (
    CLAUDE_MD_FILE,
    CONCEPTS_DIR,
    DAILY_DIR,
    INDEX_FILE,
    LOG_FILE,
    PATTERNS_DIR,
    PROJECTS_DIR,
    TOOLS_DIR,
    WIKI_DIR,
    now_iso,
)
from utils import (
    file_hash,
    list_raw_files,
    list_wiki_articles,
    load_state,
    read_wiki_index,
    save_state,
)

ROOT_DIR = Path(__file__).resolve().parent.parent


async def compile_daily_log(log_path: Path, state: dict) -> float:
    from claude_agent_sdk import (
        AssistantMessage,
        ClaudeAgentOptions,
        ResultMessage,
        TextBlock,
        query,
    )

    log_content = log_path.read_text(encoding="utf-8")
    schema = CLAUDE_MD_FILE.read_text(encoding="utf-8")
    wiki_index = read_wiki_index()

    existing_articles_context = ""
    existing = {}
    for article_path in list_wiki_articles():
        rel = article_path.relative_to(WIKI_DIR)
        existing[str(rel)] = article_path.read_text(encoding="utf-8")

    if existing:
        parts = []
        for rel_path, content in existing.items():
            parts.append(f"### wiki/{rel_path}\n```markdown\n{content}\n```")
        existing_articles_context = "\n\n".join(parts)

    timestamp = now_iso()

    prompt = f"""Ты — компилятор базы знаний Карпати. Читаешь дневной лог сессий
и извлекаешь из него структурированные вики-страницы.

## Схема вики (CLAUDE.md)

{schema}

## Текущий индекс

{wiki_index}

## Существующие страницы

{existing_articles_context if existing_articles_context else "(страниц ещё нет)"}

## Дневной лог для компиляции

**Файл:** {log_path.name}

{log_content}

## Задача

Прочитай лог и создай/обнови вики-страницы строго по схеме из CLAUDE.md.
Пиши страницы на русском языке (технические термины можно оставить на английском).

### Правила:

1. **Проекты** → `wiki/projects/<slug>.md`
   - Создавай страницу если в логе упоминается новый проект
   - Обновляй существующую если есть новая информация
   - Frontmatter: type, name, status, stack, ai_tools, repo, created, updated
   - Секции: Обзор, Стек и инструменты, Ключевые решения, Текущее состояние, Уроки, Связанное

2. **Инструменты** → `wiki/tools/<name>.md`
   - Создавай страницу для каждого нового инструмента/библиотеки/сервиса
   - Frontmatter: type, name, category, used_in

3. **Паттерны** → `wiki/patterns/<slug>.md`
   - Создавай страницу если обнаружен повторяемый подход или паттерн
   - Frontmatter: type, name, tags, used_in

4. **Концепции** → `wiki/concepts/<slug>.md`
   - Создавай страницу для технических концепций и архитектурных идей
   - Frontmatter: type, name, tags

5. **Обнови `index.md`** (корневой файл):
   - Добавь новые строки в соответствующие таблицы
   - Формат: `| [Название](wiki/path/slug.md) | статус/категория | Описание |`

6. **Добавь запись в `log.md`** (корневой файл):
   ```
   ## [{timestamp[:10]}] compile | {log_path.name}
   - Создано: [список страниц]
   - Обновлено: [список страниц]
   ```

### Пути файлов:
- Проекты: {PROJECTS_DIR}
- Инструменты: {TOOLS_DIR}
- Паттерны: {PATTERNS_DIR}
- Концепции: {CONCEPTS_DIR}
- Индекс: {INDEX_FILE}
- Лог: {LOG_FILE}

### Стандарты качества:
- Каждая страница должна иметь полный YAML frontmatter
- Пиши кратко, используй bullet points
- Дата в ISO формате: YYYY-MM-DD
- Slug = строчные буквы, дефисы вместо пробелов, латиница
- Если в логе мало данных — создавай минимальные страницы, дополним потом
- Не выдумывай детали которых нет в логе
"""

    cost = 0.0

    try:
        async for message in query(
            prompt=prompt,
            options=ClaudeAgentOptions(
                cwd=str(ROOT_DIR),
                system_prompt={"type": "preset", "preset": "claude_code"},
                allowed_tools=["Read", "Write", "Edit", "Glob", "Grep"],
                permission_mode="acceptEdits",
                max_turns=30,
            ),
        ):
            if isinstance(message, AssistantMessage):
                pass
            elif isinstance(message, ResultMessage):
                cost = message.total_cost_usd or 0.0
                print(f"  Стоимость: ${cost:.4f}")
    except Exception as e:
        print(f"  Ошибка: {e}")
        return 0.0

    rel_path = log_path.name
    state.setdefault("ingested", {})[rel_path] = {
        "hash": file_hash(log_path),
        "compiled_at": now_iso(),
        "cost_usd": cost,
    }
    state["total_cost"] = state.get("total_cost", 0.0) + cost
    save_state(state)

    return cost


def main():
    parser = argparse.ArgumentParser(description="Компилятор дневных логов в вики-страницы")
    parser.add_argument("--all", action="store_true", help="Перекомпилировать всё")
    parser.add_argument("--file", type=str, help="Конкретный файл дневного лога")
    parser.add_argument("--dry-run", action="store_true", help="Показать что будет скомпилировано")
    args = parser.parse_args()

    state = load_state()

    if args.file:
        target = Path(args.file)
        if not target.is_absolute():
            target = DAILY_DIR / target.name
        if not target.exists():
            target = ROOT_DIR / args.file
        if not target.exists():
            print(f"Ошибка: {args.file} не найден")
            sys.exit(1)
        to_compile = [target]
    else:
        all_logs = list_raw_files()
        if args.all:
            to_compile = all_logs
        else:
            to_compile = []
            for log_path in all_logs:
                rel = log_path.name
                prev = state.get("ingested", {}).get(rel, {})
                if not prev or prev.get("hash") != file_hash(log_path):
                    to_compile.append(log_path)

    if not to_compile:
        print("Нечего компилировать — все дневные логи актуальны.")
        return

    print(f"{'[DRY RUN] ' if args.dry_run else ''}Файлов для компиляции ({len(to_compile)}):")
    for f in to_compile:
        print(f"  - {f.name}")

    if args.dry_run:
        return

    total_cost = 0.0
    for i, log_path in enumerate(to_compile, 1):
        print(f"\n[{i}/{len(to_compile)}] Компиляция {log_path.name}...")
        cost = asyncio.run(compile_daily_log(log_path, state))
        total_cost += cost
        print("  Готово.")

    articles = list_wiki_articles()
    print(f"\nКомпиляция завершена. Итого: ${total_cost:.2f}")
    print(f"Страниц в вики: {len(articles)}")


if __name__ == "__main__":
    main()
