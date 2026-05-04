# Wiki Schema — Vibe-Coding Projects

## Purpose

This vault is a persistent knowledge base about the owner's personal vibe-coding projects built with AI tools (primarily Claude Code). It serves as long-term memory across sessions — so Claude can quickly get context on any project, understand past decisions, known patterns, and lessons learned.

The owner speaks Russian. Communicate in Russian unless asked otherwise.

## Directory Structure

```
/
├── CLAUDE.md          ← this file (schema)
├── index.md           ← catalog of all wiki pages
├── log.md             ← append-only activity log
├── raw/               ← source documents (never modify)
│   └── assets/        ← downloaded images
└── wiki/
    ├── projects/      ← one page per project
    ├── tools/         ← AI tools, frameworks, libraries
    ├── patterns/      ← reusable approaches and code patterns
    ├── concepts/      ← technical concepts, architectures
    └── skills/        ← playbooks: how to do specific tasks (design, API, auth, etc.)
```

## Page Conventions

### Project pages (`wiki/projects/<slug>.md`)
```yaml
---
type: project
name: Project Name
status: active | paused | completed | idea
stack: [python, react, ...]
ai_tools: [claude-code, cursor, ...]
repo: path or URL if exists
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```
Sections: Overview, Stack & Tools, Key Decisions, Current State, Lessons Learned, Related.

### Tool pages (`wiki/tools/<name>.md`)
```yaml
---
type: tool
name: Tool Name
category: ai-assistant | framework | library | service
used_in: [project-slug, ...]
---
```

### Pattern pages (`wiki/patterns/<slug>.md`)
```yaml
---
type: pattern
name: Pattern Name
tags: [frontend, backend, ai, ...]
used_in: [project-slug, ...]
---
```

### Concept pages (`wiki/concepts/<slug>.md`)
```yaml
---
type: concept
name: Concept Name
tags: [...]
---
```

### Skill pages (`wiki/skills/<slug>.md`)
```yaml
---
type: skill
name: Skill Name
tags: [design, backend, frontend, ai, ...]
---
```
Sections: Что это, Процесс (пошагово), Промпты и инструкции, Где брать информацию, Примеры.

## Operations

### On session start
1. Read `index.md` to get an overview of everything in the wiki.
2. If the user mentions a project, read the relevant `wiki/projects/<slug>.md`.
3. Note the last few entries in `log.md` to understand recent activity.
4. When the user asks to do something (design, API, auth, etc.) — check `wiki/skills/` for a matching playbook and follow it.

### Ingest (new project or update)
When the user describes a new project or shares notes/decisions:
1. Create or update the project page in `wiki/projects/`.
2. Create/update referenced tool or pattern pages.
3. Update `index.md`.
4. Append to `log.md`: `## [YYYY-MM-DD] ingest | Project Name — brief description`.

### Query
When the user asks about past projects, patterns, or decisions:
1. Scan `index.md` for relevant pages.
2. Read those pages.
3. Synthesize the answer. If the answer is valuable (e.g. a comparison, a pattern discovered), file it as a new page.

### Lint (periodic health check)
Ask Claude to run lint when the wiki feels stale:
- Find orphan pages (no inbound links).
- Find contradictions between project pages.
- Find projects without "Lessons Learned" section.
- Find tools mentioned in projects but lacking their own page.

## Style Rules
- All wiki pages written in Russian (unless technical terms).
- Keep pages concise — prefer bullet points over paragraphs.
- Every page must appear in `index.md`.
- Dates in ISO format: `YYYY-MM-DD`.
- When updating a page, always update the `updated:` frontmatter field.
