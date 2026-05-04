---
type: concept
name: Free-for-Dev — бесплатные сервисы для разработчиков
tags: [infrastructure, cloud, hosting, database, auth, ai, tools]
source: https://free-for.dev
updated: 2026-04-18
---

# Free-for-Dev: Бесплатные сервисы для разработчиков

Каталог сервисов с бесплатными тарифами. Использовать как первый ориентир при выборе инфраструктуры для новых проектов.

> Полный список: https://free-for.dev

---

## ☁️ Облачные провайдеры (большая тройка)

| Провайдер | Что бесплатно |
|-----------|--------------|
| **Google Cloud** | App Engine, Firestore 1GB, Cloud Run 2M req/мес, Functions 2M/мес, BigQuery 1TB/мес |
| **AWS** | EC2 t2.micro 750ч (12 мес), Lambda 1M req/мес, S3 5GB, RDS 750ч (12 мес) |
| **Azure** | VM B1S (12 мес), Functions 1M/мес, Cosmos DB 25GB, Static Web Apps |
| **Oracle Cloud** | 4 ARM-ядра / 24GB RAM навсегда, 200GB блочного хранилища, 10TB трафика |
| **Cloudflare** | CDN + DDoS, Workers 100K req/день, R2 10GB, D1 SQLite, Pages (500 сборок/мес) |

**Рекомендация:** Oracle Cloud и Cloudflare — лучший free tier для hobby-проектов навсегда.

---

## 🏠 Хостинг и деплой

### Статика и фронтенд
| Сервис | Что бесплатно |
|--------|--------------|
| **Vercel** | Unlimited, global CDN, preview URLs, идеален для Next.js |
| **Netlify** | 300 build minutes/мес, 30GB bandwidth |
| **Cloudflare Pages** | 500 сборок/мес, unlimited static |
| **Surge.sh** | Unlimited статических сайтов, custom domain |
| **Kinsta Static** | 100 сайтов, 100GB bandwidth, Cloudflare CDN |

### Полноценный бэкенд (PaaS)
| Сервис | Что бесплатно |
|--------|--------------|
| **Render** | Web services, databases, static — всё в одном, free SSL |
| **Railway** | $5 кредитов/мес |
| **Deno Deploy** | 100K req/день, edge worldwide |
| **Appwrite** | Unlimited проектов, DB + Auth + Storage + Functions |
| **Northflank** | 2 сервиса, 2 cron, 1 база |

---

## 🗄️ Базы данных

| Тип | Сервис | Лимит |
|-----|--------|-------|
| **PostgreSQL** | Supabase | 500MB, Auth, Realtime, Storage |
| **PostgreSQL** | Neon | 0.5GB, 100 проектов, serverless |
| **PostgreSQL** | Nile | 1GB, для B2B, с multi-tenancy |
| **PostgreSQL** | Prisma Postgres | 500MB, 5 баз, интеграция с ORM |
| **SQLite Edge** | Turso | 9GB, 500 баз, 1B row reads/мес |
| **MongoDB** | Atlas | 512MB |
| **Redis** | Upstash | 500K команд/мес, serverless |
| **Vector DB** | Qdrant | 0.5 vCPU, 1GB RAM, 4GB disk |
| **Graph DB** | Neo4j Aura | 200K nodes, 400K relationships |

---

## 🔐 Аутентификация

| Сервис | Лимит | Особенности |
|--------|-------|-------------|
| **Clerk** | 50K MAU | Готовые UI компоненты |
| **Auth0** | 25K MAU | SSO, Custom domain |
| **WorkOS** | 1M MAU | Email+pass, социальные, MFA |
| **Supabase Auth** | Входит в BaaS | Встроено |
| **SuperTokens** | 5K MAU | Open source, self-hosted |
| **Kinde** | 7,5K MAU | Быстрая интеграция |
| **Stack Auth** | 10K MAU | Open source, developer-friendly |

---

## 🧩 BaaS (Backend-as-a-Service)

| Сервис | Что включает |
|--------|-------------|
| **Supabase** | PostgreSQL + Auth + Storage + Realtime — лучший выбор |
| **Appwrite** | DB + Auth + Storage + Functions + Realtime |
| **Nhost** | PostgreSQL + GraphQL + Auth + Storage + Functions |
| **Convex** | Реактивный BaaS, 1M записей, 5M вызовов/мес |
| **Firebase** | Firestore 1GB, Auth, Functions (через GCP) |

---

## 🤖 AI и GenAI

| Сервис | Что бесплатно |
|--------|--------------|
| **OpenRouter** | Бесплатные модели: DeepSeek R1/V3, Llama, Moonshot |
| **Pollinations.AI** | Генерация изображений, без регистрации и API-ключей |
| **Hugging Face** | 30K символов/мес, модели NLP |
| **Mediaworkbench** | 100K слов: Azure OpenAI, DeepSeek, Gemini |
| **Keywords AI** | 10K req/мес, мониторинг 200+ LLM |
| **Langfuse** | 50K observations/мес, LLM observability |

---

## 📧 Email

| Сервис | Лимит |
|--------|-------|
| **Resend** | 3K писем/мес, 1 домен |
| **Brevo** | 300 писем/день |
| **Mailchimp** | 500 контактов, 1K писем/мес |

---

## 📊 Мониторинг

| Сервис | Что бесплатно |
|--------|--------------|
| **Grafana Cloud** | 3 пользователя, 10K Prometheus series, 50GB логов |
| **New Relic** | 100GB/мес данных, 1 пользователь |
| **Better Stack** | 10 мониторов, 3-мин интервал, статус-страница |
| **Sentry** | Crash reporting (через Managed Data Services) |

---

## 🔧 Инфраструктура и DevOps

| Категория | Рекомендации |
|-----------|-------------|
| **CI/CD** | GitHub Actions (2000 мин/мес), GitLab CI, Bitbucket Pipelines |
| **Репозиторий** | GitHub (unlimited приватных), GitLab (5 участников) |
| **CDN** | Cloudflare (лучший выбор, бесплатно) |
| **DNS** | Cloudflare DNS, deSEC |
| **Туннели** | Cloudflare Tunnel (без регистрации) |
| **Секреты** | HashiCorp Vault (self-hosted) |

---

## 🎨 Design & UI

| Сервис | Что бесплатно |
|--------|--------------|
| **Figma** | 3 проекта |
| **TinyMCE** | Rich text editor, unlimited |
| **Coolors** | Генератор палитр |

---

## 💡 Стратегия выбора стека (vibe-coding проекты)

```
Фронтенд:     Vercel (Next.js) или Cloudflare Pages
BaaS:         Supabase (PostgreSQL + Auth + Storage) → лучший выбор
Auth:         Встроенный в Supabase или Clerk
База данных:  Neon (если нужен чистый PG) / Turso (edge SQLite)
AI интеграция: OpenRouter (бесплатные модели) + Langfuse (мониторинг)
Email:        Resend
Мониторинг:   Better Stack (uptime) + Grafana Cloud (метрики)
CDN/защита:   Cloudflare (всегда)
```
