# Karpathy Wiki — Template

Шаблон персональной вики-базы знаний для vibe-coding проектов с ИИ
(метод Карпати). Один и тот же «движок» можно развернуть в любом офисе,
а память и контент будут локальные для каждой компании.

## Что внутри

**Ядро (общее на всех ПК):**
- `CLAUDE.md` — схема вики и инструкции для Claude Code
- `hooks/` — Python-хуки SessionStart / SessionEnd / PreCompact
- `scripts/` — `flush.py` (агент извлечения знаний), `compile.py` (компилятор daily → wiki)
- `wiki/skills/`, `wiki/concepts/` — наработанные скиллы и справочники
- `.claude/settings.json`, `.mcp.json.example`, `.env.example`, `.obsidian/`

**Локальное (генерится при первом запуске):**
- `.memory/MEMORY.md` — auto-memory Claude Code про этот офис
- `wiki/projects/`, `wiki/tools/`, `wiki/patterns/` — контент компании
- `daily/` — дневные логи сессий
- `raw/` — входящие документы

## Развёртывание в новом офисе

### Через GitHub Template (рекомендую)

```powershell
# 1. Создать новый приватный репо из template
gh repo create my-office-wiki --private --template JB-StudioCode/karpathy-wiki-template

# 2. Склонировать
git clone https://github.com/JB-StudioCode/my-office-wiki.git
cd my-office-wiki

# 3. Запустить bootstrap
powershell -ExecutionPolicy Bypass -File .\init.ps1
```

`init.ps1` спросит «домен этого офиса» (cranes / ads / etc), создаст
`.memory/MEMORY.md` с первой записью, скопирует `.env.example` → `.env`,
запустит `uv sync`.

### Что нужно установить заранее

- **Git** — `winget install Git.Git`
- **GitHub CLI** — `winget install GitHub.cli`
- **uv** — `winget install astral-sh.uv` (для движка hooks/flush)
- **Claude Code** — `npm i -g @anthropic-ai/claude-code`
- **Obsidian** (опционально) — открыть папку как vault для вики-навигации

### После init.ps1

1. Открой `.env` и впиши токены:
   - `GITHUB_PERSONAL_ACCESS_TOKEN` — https://github.com/settings/tokens (scope: `repo`, `read:user`)
   - `MCP_SSH_PATH`, `SSH_*` — если используешь mcp-ssh
2. Загрузи `.env` в окружение (или установи переменные через
   System Properties → Environment Variables → User), чтобы
   Claude Code подхватил их при запуске MCP-серверов.
3. Запусти `claude` в этой папке.

## Как работает память «в кармане»

При первом старте сессии `hooks/session-start.py` автоматически
создаёт **junction** между:
- `<wiki>/.memory/` (живёт внутри репо)
- `~/.claude/projects/<slug>/memory/` (туда смотрит Claude Code)

`<slug>` — путь к wiki, преобразованный по правилам Claude Code
(`:`, `\`, `/`, ` ` → `-`).

Junction = жёсткая ссылка между папками в Windows, не требует прав admin.
Это значит:
- Память живёт **в самой вики** (`.memory/`), а не в `~/.claude/`
- Память едет в git вместе с репо (если хочешь — можно раскомментировать
  правила в `.gitignore` и закоммитить её)
- На новом ПК достаточно склонировать репо и запустить `init.ps1` —
  junction пересоздастся автоматически

По умолчанию `.gitignore` исключает `.memory/MEMORY.md` (контент
персональный), но архитектура позволяет тебе самому решить —
коммитить память или нет.

## Как работает движок

```
сессия Claude → SessionEnd hook → flush.py → daily/<today>.md
                                                ↓
                  после 18:00 → compile.py → wiki/projects/, wiki/tools/, ...
                                                ↓
                                            обновляет index.md, log.md
```

- **`session-start.py`** при старте инжектит `index.md` + последние записи
  `log.md` + сегодняшний `daily/`, чтобы Claude помнил историю
- **`session-end.py`** / **`pre-compact.py`** сохраняют транскрипт диалога
  в `scripts/`, запускают `flush.py` фоном
- **`flush.py`** через Claude Agent SDK суммирует диалог в `daily/<today>.md`,
  после 18:00 триггерит `compile.py`
- **`compile.py`** превращает `daily/*.md` в страницы `wiki/`,
  обновляет `index.md` и `log.md`

## Безопасность

- Никогда не коммить `.env`, `.mcp.json`, `*.conf` — они в `.gitignore`
- `settings.local.json` тоже исключён (там обычно локальные allow-листы
  и пути)
- Если случайно закоммитил токен — отозви на
  https://github.com/settings/tokens (новый коммит не помогает,
  токен попал в git history)
