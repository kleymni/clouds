---
type: skill
name: MCP Server Builder
tags: [mcp, backend, ai, typescript, python]
raw_source: raw/mcp-builder-extracted/mcp-builder/
---

# MCP Server Builder

## Что это

Навык создания MCP (Model Context Protocol) серверов — позволяют LLM взаимодействовать с внешними сервисами через инструменты (tools). Качество сервера измеряется тем, насколько хорошо он помогает агентам решать реальные задачи.

## Стек

- **Язык**: TypeScript (рекомендован) или Python (FastMCP)
- **Транспорт**: Streamable HTTP для удалённых серверов, stdio для локальных

## Процесс (4 фазы)

### Фаза 1: Исследование и планирование

- Изучить MCP-спецификацию: `https://modelcontextprotocol.io/sitemap.xml`
- Прочитать [MCP Best Practices](../../raw/mcp-builder-extracted/mcp-builder/reference/mcp_best_practices.md)
- Загрузить SDK docs:
  - Python: `https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/main/README.md`
  - TypeScript: `https://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/main/README.md`
- Изучить API целевого сервиса, определить ключевые endpoints

**Принципы дизайна:**
- Приоритет — полное покрытие API, а не высокоуровневые workflow-инструменты
- Имена инструментов: `service_action` (напр. `github_create_issue`)
- Ошибки должны содержать конкретные шаги для исправления

### Фаза 2: Реализация

- Настроить структуру проекта (см. гайды в `raw/`)
- Создать общие утилиты: API-клиент, обработка ошибок, форматирование, пагинация
- Для каждого tool:
  - Input schema: Zod (TS) или Pydantic (Python)
  - Output schema: `structuredContent` + текст
  - Аннотации: `readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint`
  - Async/await для I/O

### Фаза 3: Ревью и тестирование

- DRY, единый стиль обработки ошибок, полное покрытие типами
- TypeScript: `npm run build` → MCP Inspector `npx @modelcontextprotocol/inspector`
- Python: `python -m py_compile server.py` → MCP Inspector

### Фаза 4: Создание эвалюаций

- 10 вопросов для проверки что LLM может пользоваться сервером
- Каждый вопрос: независимый, read-only, сложный, реалистичный, верифицируемый
- Формат: XML-файл `<evaluation><qa_pair><question>...</question><answer>...</answer></qa_pair></evaluation>`
- Скрипт запуска: `raw/mcp-builder-extracted/mcp-builder/scripts/evaluation.py`

## Где брать информацию

| Ресурс | Путь |
|--------|------|
| MCP Best Practices | `raw/mcp-builder-extracted/mcp-builder/reference/mcp_best_practices.md` |
| Python гайд | `raw/mcp-builder-extracted/mcp-builder/reference/python_mcp_server.md` |
| TypeScript гайд | `raw/mcp-builder-extracted/mcp-builder/reference/node_mcp_server.md` |
| Evaluation гайд | `raw/mcp-builder-extracted/mcp-builder/reference/evaluation.md` |
| MCP спека | https://modelcontextprotocol.io/sitemap.xml |
