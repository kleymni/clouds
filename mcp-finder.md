---
type: skill
name: MCP Finder — поиск готовых MCP серверов
tags: [mcp, claude, tools, productivity]
updated: 2026-04-19
---

# MCP Finder

## Что это

Навык быстрого поиска готового MCP-сервера под задачу — вместо того чтобы писать с нуля.

## Процесс (каждый раз)

### 1. Проверить каталог вики
Сначала смотреть [wiki/concepts/mcp-servers-catalog.md](../concepts/mcp-servers-catalog.md) — там уже отобранные серверы.

### 2. Если не нашёл — искать на GitHub

**Основные источники (по приоритету):**

| Источник | Сильная сторона |
|----------|----------------|
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | Самая активная коллекция, хорошая фильтрация |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | Официальные от Anthropic |
| [TensorBlock/awesome-mcp-servers](https://github.com/TensorBlock/awesome-mcp-servers) | 7260+ серверов, самый полный |

**Поиск внутри репо:** Ctrl+F по названию сервиса (Stripe, Notion, Telegram...)

### 3. Критерии выбора

- ✅ Коммиты в последние 3 месяца
- ✅ TypeScript/JS (📇) — предпочтительнее на Windows
- ✅ Есть README с примером конфига
- ⚠️ Python (🐍) — работает, но больше зависимостей
- ❌ Последний коммит > 1 года — искать альтернативу

### 4. Установка и тест

```bash
# Быстрый тест без установки
npx <имя-пакета>

# Добавить в settings.json
# Перезапустить: /mcp в Claude Code
```

### 5. Обновить каталог в вики

Если нашёл полезный сервер — добавить в [mcp-servers-catalog.md](../concepts/mcp-servers-catalog.md).

---

## Запрос для поиска

Когда пользователь хочет интегрировать внешний сервис, спросить себя:

> "Есть ли MCP-сервер для [Stripe / Telegram / Airtable / ...]?"

Проверить каталог → если нет → поискать на GitHub → если нашёл → предложить установить → если нет → предложить написать через MCP Builder.

