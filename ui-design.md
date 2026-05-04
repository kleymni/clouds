---
type: skill
name: UI/UX Design
tags: [design, ui, ux, frontend, visual]
sources:
  - https://github.com/VoltAgent/awesome-design-md (68 DESIGN.md от реальных брендов)
  - https://getdesign.md (полный каталог)
updated: 2026-04-18
---

# UI/UX Design

## Что это

Навык построения современного UI/UX на основе анализа дизайн-систем 68 ведущих брендов (Apple, Stripe, Vercel, Notion, Spotify, Tesla, Uber, Airbnb, Figma, Cursor, Supabase и др.).

Цель — создавать интерфейсы которые **воспринимаются как современные** и соответствуют ожиданиям широкой аудитории, а не выглядят как "AI slop".

---

## Процесс (каждый раз)

### 1. Определить архетип дизайна

Перед началом — выбрать один архетип исходя из типа продукта:

| Архетип | Подходит для | Примеры брендов |
|---------|-------------|-----------------|
| **Premium Minimal** | Продуктовые страницы, лендинги, luxury | Apple, Tesla, Vercel |
| **Dark Developer** | Dev-инструменты, IDE, терминалы, dashboards | Cursor, Supabase, Raycast, OpenCode |
| **Warm Human** | Workspace, документация, B2C приложения | Notion, Airbnb |
| **Bold Statement** | Media, music, mobility, marketplace | Spotify, Uber, Stripe |
| **Playful Professional** | Design tools, creative platforms, SaaS | Figma, Framer |
| **Fintech Precision** | Банки, крипта, платёжные системы | Revolut, Stripe, Coinbase, Wise |

### 2. Выбрать цветовую систему

Каждый архетип диктует свою палитру:

| Архетип | Фон | Акцент | Текст |
|---------|-----|--------|-------|
| Premium Minimal | #FFFFFF / #F5F5F5 | Один нейтральный | #000 / #111 |
| Dark Developer | #0A0A0A / #111 | Градиент или яркий | #E5E5E5 |
| Warm Human | #FFFBF5 / #F7F6F3 | Тёплый (coral, sage) | #37352F |
| Bold Statement | #000 или brand-цвет | 1 signature цвет | #FFF |
| Playful Professional | #FFF или #1A1A1A | Мультицвет | #333 |
| Fintech Precision | #0D0D0D | Gradient card | #FFF |

**Правило:** максимум 2 брендовых цвета + нейтральная шкала (3-5 оттенков серого).

### 3. Типографика

**Стек шрифтов по архетипу:**
- Premium Minimal → SF Pro / system-ui, weight 300-400, крупные заголовки
- Dark Developer → Geist / JetBrains Mono для кода, Inter для текста
- Warm Human → Serif (Playfair, Lora) для заголовков + Sans для текста
- Bold Statement → Тяжёлые жирные шрифты (weight 700-900), tight tracking
- Fintech Precision → Clean sans-serif, tabular nums для цифр

**Иерархия (всегда 3-4 уровня max):**
```
H1: 48-72px, bold/black
H2: 32-40px, semibold
H3: 20-24px, medium
Body: 14-16px, regular
Caption: 12px, regular, muted color
```

### 4. Система отступов

Базовая сетка — **8px**. Все отступы кратны 8:
```
xs: 4px   (иконки, теги)
sm: 8px   (внутри компонентов)
md: 16px  (между элементами)
lg: 24px  (секции внутри блока)
xl: 48px  (между секциями)
2xl: 80px (hero-отступы)
```

### 5. Компоненты — принципы

**Border-radius:** выбрать ОДИН радиус и держать его везде:
- Sharp (0-2px) → Fintech, Premium Minimal
- Soft (6-8px) → Developer, Warm
- Rounded (12-16px) → Consumer, Playful

**Тени:** использовать экономно:
- Dark-тема → тени почти не нужны, используй border 1px #ffffff10
- Light-тема → одна лёгкая тень: `0 1px 3px rgba(0,0,0,0.12)`

**Кнопки:**
- Primary: brand-цвет, высококонтрастный текст
- Secondary: outline или ghost
- Только 2 размера: md (default) и sm

### 6. Layout

**Структура страницы:**
```
Nav (sticky, 60-64px высота)
Hero (full-viewport или 80vh для лендингов)
Content sections (max-width: 1200px, padding: 0 24px)
Footer
```

**Сетка:**
- 12-колоночная для сложных layouts
- 3-4 колонки для карточек
- Всегда оставлять breathing room: контент max 65-70% ширины для текста

---

## Универсальные принципы (из анализа 68 брендов)

### ✅ Что делают все топ-бренды

1. **Signature element** — один узнаваемый элемент (Stripe purple gradient, Spotify green, Apple whitespace, Vercel monochrome)
2. **Restraint** — меньше элементов, больше воздуха. Если сомневаешься — убери
3. **Dark mode как приоритет** для dev/tech продуктов (>70% современных dev-инструментов)
4. **Градиент как акцент**, не как фон — тонкий, направленный
5. **Фотография / иллюстрация** несёт коммуникацию — у Apple, Tesla, Airbnb UI почти невидимый
6. **Консистентность** — одинаковый радиус, одинаковые отступы, одинаковые веса везде
7. **Иерархия через пространство**, а не через цвет и рамки

### ❌ AI Slop — что НЕЛЬЗЯ делать

- Центрировать всё подряд (текст, кнопки, секции)
- Purple/blue gradient на каждом элементе
- Inter шрифт без мысли (только потому что "стандартный")
- Одинаковые rounded corners на ВСЁМ (8px везде = скучно)
- Слишком много цветов (3+ брендовых = хаос)
- Card-grid с одинаковыми тенями на всё
- Emoji в заголовках и кнопках
- Stroke/outline на каждом компоненте
- Анимации ради анимаций

---

## Архетипы подробно

### Premium Minimal (Apple/Tesla/Vercel)
```
Философия: "меньше = больше"
Фон: чисто белый или почти чёрный
Типографика: light weight (300), крупная, много воздуха
Изображения: fullscreen, cinematic quality
UI: почти невидимый, не мешает контенту
Гарантия: если сомневаешься — увеличь whitespace
```

### Dark Developer (Cursor/Supabase/Raycast)
```
Философия: функционально + красиво
Фон: #0A0A0A или #111111
Акцент: 1 gradient или 1 яркий цвет (emerald, violet, cyan)
Border: 1px solid rgba(255,255,255,0.08)
Типографика: Geist или Inter, medium weight
Code blocks: monospace, syntax highlighting
Анимации: subtle, fast (150-200ms)
```

### Warm Human (Notion/Airbnb)
```
Философия: тепло + доступность
Фон: off-white (#FFFBF5, #F7F6F3)
Акцент: coral, warm orange, soft green
Типографика: serif заголовки + sans body
Компоненты: rounded (12-16px), мягкие тени
Иконки: outline, не filled
Ощущение: уютное, не корпоративное
```

### Bold Statement (Spotify/Uber/Stripe)
```
Философия: узнаваемость через смелость
1 signature цвет — используется агрессивно
Типографика: heavy weight (700-900), tight letter-spacing
Контрасты: максимальные (чёрное на белом или наоборот)
Анимации: energetic, выражают бренд
```

### Fintech Precision (Revolut/Stripe/Coinbase)
```
Философия: доверие через порядок
Фон: тёмный (#0D0D0D или #0A0F1E)
Карточки: gradient (subtle, 1-2 цвета)
Числа: tabular-nums, monospace или очень чёткий sans
Цвет успеха: зелёный. Цвет ошибки: красный. Без исключений
Иконки: filled, простые
```

---

## Референсы при разработке

**Посмотреть полный DESIGN.md любого бренда:**
```
https://getdesign.md/{brand}/design-md
```

**Доступные бренды:** airbnb, apple, bmw, cursor, ferrari, figma, framer, ibm, linear, lovable, mintlify, miro, mistral, mongodb, notion, nvidia, opencode, pinterest, raycast, revolut, spotify, stripe, supabase, tesla, uber, vercel, webflow, wise, zapier и др.

**Установить DESIGN.md в проект:**
```bash
npx getdesign@latest add {brand}
```

**GitHub репозиторий:**
https://github.com/VoltAgent/awesome-design-md

---

## Чеклист перед сдачей

- [ ] Выбран один архетип и выдержан до конца
- [ ] Максимум 2 брендовых цвета
- [ ] Один border-radius на все компоненты
- [ ] Отступы кратны 8px
- [ ] Типографическая иерархия 3-4 уровня
- [ ] Dark mode если dev-продукт
- [ ] Нет центрирования без причины
- [ ] Нет Inter без осознанного выбора
- [ ] Нет emoji в UI без причины
- [ ] Есть breathing room — воздух между секциями
