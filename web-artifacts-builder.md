---
type: skill
name: Web Artifacts Builder
tags: [frontend, react, ui, artifacts, claude-ai, typescript]
raw_source: (удалено после обработки)
---

# Web Artifacts Builder

## Что это

Создание сложных многокомпонентных HTML-артефактов для claude.ai с использованием современного frontend-стека. Используется когда нужен state management, routing или компоненты shadcn/ui.

**Не использовать** для простых одиночных HTML/JSX файлов.

## Стек

React 18 + TypeScript + Vite + Parcel (бандлинг) + Tailwind CSS + shadcn/ui

## Процесс

### 1. Инициализация проекта
```bash
bash scripts/init-artifact.sh <project-name>
cd <project-name>
```
Создаёт проект с: React + TS, Tailwind 3.4.1, shadcn/ui (40+ компонентов), path aliases `@/`, Parcel.

### 2. Разработка артефакта
Редактировать сгенерированные файлы. Использовать компоненты shadcn/ui.

### 3. Бандлинг в один HTML
```bash
bash scripts/bundle-artifact.sh
```
Создаёт `bundle.html` — самодостаточный файл со всем JS, CSS, зависимостями.

### 4. Показать пользователю
Поделиться `bundle.html` как артефакт в разговоре.

### 5. Тестирование (опционально)
Только если попросили или возникли проблемы. Не делать заранее — добавляет задержку.

## Принципы дизайна

**Избегать "AI slop":**
- Не использовать чрезмерно центрированные лейауты
- Не использовать purple gradients
- Не использовать одинаковые rounded corners везде
- Не использовать шрифт Inter по умолчанию

## Ресурсы

- shadcn/ui компоненты: https://ui.shadcn.com/docs/components
