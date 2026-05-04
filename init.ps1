# Karpathy Wiki — Bootstrap скрипт первого запуска.
#
# Использование:
#   1. Клонировать репо/использовать template:
#      gh repo create my-office-wiki --private --template JB-StudioCode/karpathy-wiki-template
#      git clone https://github.com/<user>/<repo>.git
#   2. cd <repo>
#   3. powershell -ExecutionPolicy Bypass -File .\init.ps1

[CmdletBinding()]
param(
    [string]$Domain = "",
    [switch]$SkipUvSync,
    [switch]$OpenVSCode
)

$ErrorActionPreference = "Stop"
$ROOT = Split-Path -Parent $PSCommandPath
Set-Location $ROOT

Write-Host "=== Karpathy Wiki — Bootstrap ===" -ForegroundColor Cyan
Write-Host "Wiki root: $ROOT" -ForegroundColor DarkGray
Write-Host ""

# --- 1. Проверка что это template-папка ---
if (-not (Test-Path "CLAUDE.md") -or -not (Test-Path ".memory/MEMORY.md.template")) {
    Write-Host "ОШИБКА: не похоже на корень wiki-template." -ForegroundColor Red
    Write-Host "Запускай init.ps1 из корня склонированного репо." -ForegroundColor Red
    exit 1
}

# --- 2. Спросить домен офиса если не передан ---
if (-not $Domain) {
    Write-Host "Какой домен у этого офиса?" -ForegroundColor Yellow
    Write-Host "  Примеры: cranes (производство кранов), ads (рекламное агентство),"
    Write-Host "           personal (личные проекты), real-estate, logistics..."
    $Domain = Read-Host "Домен"
    if (-not $Domain) {
        Write-Host "Домен обязателен. Прерываю." -ForegroundColor Red
        exit 1
    }
}

$Domain = $Domain.Trim()
Write-Host "→ Домен: $Domain" -ForegroundColor Green

# --- 3. Создать .memory/MEMORY.md и .memory/domain.md ---
$MemoryFile = Join-Path $ROOT ".memory\MEMORY.md"
$DomainFile = Join-Path $ROOT ".memory\domain.md"

if (Test-Path $MemoryFile) {
    Write-Host "→ .memory/MEMORY.md уже существует, пропускаю" -ForegroundColor DarkGray
} else {
    $template = Get-Content (Join-Path $ROOT ".memory\MEMORY.md.template") -Raw -Encoding UTF8
    $hint = "контекст работы — $Domain"
    $memContent = $template.Replace("{{DOMAIN_HINT}}", $hint)
    [System.IO.File]::WriteAllText($MemoryFile, $memContent, [System.Text.UTF8Encoding]::new($false))
    Write-Host "→ .memory/MEMORY.md создан" -ForegroundColor Green
}

if (-not (Test-Path $DomainFile)) {
    $domainContent = @"
---
name: Домен этого офиса
description: Сфера деятельности компании — задаёт контекст для всех проектов в этой wiki
type: project
---

**Домен:** $Domain

**Создано:** $(Get-Date -Format 'yyyy-MM-dd')

<!--
  Допиши сюда что важно про эту компанию: какие проекты ведутся,
  какие технологии и языки в ходу, специфика бизнеса, ключевые люди.
  Эта запись инжектится в контекст каждой сессии Claude Code.
-->
"@
    [System.IO.File]::WriteAllText($DomainFile, $domainContent, [System.Text.UTF8Encoding]::new($false))
    Write-Host "→ .memory/domain.md создан" -ForegroundColor Green
}

# --- 4. .env из .env.example ---
$EnvFile = Join-Path $ROOT ".env"
$EnvExample = Join-Path $ROOT ".env.example"
if ((Test-Path $EnvExample) -and -not (Test-Path $EnvFile)) {
    Copy-Item $EnvExample $EnvFile
    Write-Host "→ .env создан из .env.example — НЕ ЗАБУДЬ вписать токены!" -ForegroundColor Yellow
}

# --- 5. .mcp.json из .mcp.json.example (опционально) ---
$McpFile = Join-Path $ROOT ".mcp.json"
$McpExample = Join-Path $ROOT ".mcp.json.example"
if ((Test-Path $McpExample) -and -not (Test-Path $McpFile)) {
    Write-Host "→ .mcp.json.example есть, но .mcp.json не создан." -ForegroundColor DarkGray
    Write-Host "  Если нужен дополнительный MCP — скопируй example и заполни." -ForegroundColor DarkGray
}

# --- 6. uv sync ---
if (-not $SkipUvSync) {
    if (Get-Command uv -ErrorAction SilentlyContinue) {
        Write-Host ""
        Write-Host "→ uv sync (установка зависимостей)..." -ForegroundColor Cyan
        uv sync
        if ($LASTEXITCODE -ne 0) {
            Write-Host "uv sync завершился с ошибкой — возможно проблема с pyproject.toml" -ForegroundColor Yellow
        } else {
            Write-Host "→ зависимости установлены" -ForegroundColor Green
        }
    } else {
        Write-Host ""
        Write-Host "ВНИМАНИЕ: uv не установлен. Установи: winget install astral-sh.uv" -ForegroundColor Yellow
        Write-Host "Без uv движок (hooks/flush) работать НЕ будет." -ForegroundColor Yellow
    }
}

# --- 7. Проверка claude code ---
if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
    Write-Host ""
    Write-Host "ВНИМАНИЕ: claude code не установлен." -ForegroundColor Yellow
    Write-Host "Установи: npm i -g @anthropic-ai/claude-code" -ForegroundColor Yellow
}

# --- 8. Готово ---
Write-Host ""
Write-Host "=== Готово ===" -ForegroundColor Green
Write-Host ""
Write-Host "Что дальше:"
Write-Host "  1. Заполни .env (минимум — GITHUB_PERSONAL_ACCESS_TOKEN)"
Write-Host "  2. Запусти ``claude`` в этой папке"
Write-Host "  3. При первом старте session-start hook создаст junction для памяти"
Write-Host "  4. Открой эту папку в Obsidian как vault"
Write-Host ""

if ($OpenVSCode) {
    if (Get-Command code -ErrorAction SilentlyContinue) {
        Start-Process code -ArgumentList $ROOT
    }
}
