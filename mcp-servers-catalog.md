---
type: concept
name: MCP Серверы — каталог и подбор
tags: [mcp, claude, tools, ai, productivity, database, github, email]
source: https://github.com/punkpeye/awesome-mcp-servers
updated: 2026-04-19
---

# MCP Серверы — каталог и подбор

Анализ awesome-mcp-servers (punkpeye) — крупнейшая активная коллекция. Отобраны серверы полезные для vibe-coding проектов на Windows 10.

**Где искать серверы:** [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | [TensorBlock (7260+)](https://github.com/TensorBlock/awesome-mcp-servers) | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)

---

## MUST HAVE — поставить в первую очередь

| Сервер | Что делает | Установка |
|--------|-----------|-----------|
| **@github/github-mcp-server** | Управление GitHub: PR, issues, коммиты, ветки | `npx @github/github-mcp-server` |
| **supabase-mcp-server** | SQL-запросы, схема БД, управление Supabase/PostgreSQL | `npx supabase-mcp-server` |
| **@playwright/mcp** | JS-рендеринг, скрапинг, автоматизация браузера | `npx @playwright/mcp@latest` |
| **markitdown-mcp** | Конвертация PDF/Word/PPT/HTML в Markdown | `pip install markitdown-mcp` |

---

## USEFUL — добавить по мере надобности

| Сервер | Что делает | Установка |
|--------|-----------|-----------|
| **cyanheads/obsidian-mcp-server** | Чтение/запись/поиск Obsidian vault через Local REST API plugin (TS, активный) | `npx -y obsidian-mcp-server` |
| **email-mcp** | IMAP/SMTP — чтение и отправка email (Gmail, Yandex) | `npx email-mcp` |
| **mcp-server-sqlite** | Локальная SQLite БД | `npx mcp-server-sqlite` |
| **mcp-git-ingest** | Анализ структуры чужих GitHub репозиториев | `pip install mcp-git-ingest` |
| **brave-search-mcp** | Веб-поиск через Brave API (нужен ключ) | `npx brave-search-mcp-server` |
| **markcrawl** | Краулинг сайтов в чистый Markdown | `pip install markcrawl` |
| **mcp-server-duckdb** | Аналитика данных (быстрее SQLite) | `pip install mcp-server-duckdb` |
| **smart-tree** | Визуализация структуры проекта, экономия токенов | Rust-бинарник |

---

## NICE TO HAVE — ситуативно

| Сервер | Что делает |
|--------|-----------|
| **exa-mcp-server** | AI-поиск с семантической релевантностью (платный API) |
| **mcp-gdrive** | Google Drive + Sheets |
| **better-notion-mcp** | Notion (77% экономия токенов vs стандартного) |
| **backlog-mcp** | Управление задачами cross-session |
| **mongodb-lens** | MongoDB если в стеке |

---

## Конфигурация в Claude Code

Добавлять в `.claude/settings.json` проекта или `~/.claude/settings.json` глобально:

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["@github/github-mcp-server"],
      "env": { "GITHUB_TOKEN": "ghp_..." }
    },
    "supabase": {
      "command": "npx",
      "args": ["supabase-mcp-server"],
      "env": { "SUPABASE_URL": "...", "SUPABASE_KEY": "..." }
    },
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "obsidian": {
      "command": "npx",
      "args": ["-y", "obsidian-mcp-server"],
      "env": {
        "OBSIDIAN_API_KEY": "${OBSIDIAN_API_KEY}",
        "OBSIDIAN_BASE_URL": "https://127.0.0.1:27124",
        "OBSIDIAN_VERIFY_SSL": "false"
      }
    }
  }
}
```

> **Важно:** в Obsidian должен быть установлен community-plugin **"Local REST API"** (by Adam Coddington) — он поднимает локальный HTTPS на 27124 и выдаёт API-ключ.

---

## Как подбирать новые MCP серверы

1. Зайти на [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)
2. Ctrl+F по названию сервиса (Stripe, Telegram, Slack...)
3. Проверить звёзды и дату последнего коммита
4. Для Windows — предпочитать TypeScript-серверы (📇) над Python (🐍) — меньше зависимостей
5. Тестировать через `/mcp` в Claude Code

---

## Уже установлено в этом проекте

| Сервер | Где настроен |
|--------|-------------|
| `@playwright/mcp` | `.claude/settings.json` вики |

