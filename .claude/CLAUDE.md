# ShopAgent — Semana AI Data Engineer 2026

## Propósito Deste Projeto (leia antes de qualquer outra coisa)

Este repositório tem propósito duplo — **não é só o case do ShopAgent**:
1. **Canvas de prática** para todos os módulos da Formação AI Data Engineer (26 módulos, 3 layers).
2. **Fábrica de templates portáteis** — metodologias (ex: Spec-Driven Development) devem virar
   artefatos reaplicáveis em outros projetos de trabalho, não ficar amarradas ao ShopAgent.

O fluxo completo de como aulas viram KB/templates está em **`LEARNING_CHARTER.md`** — leia esse
arquivo antes de decidir onde um novo conteúdo de aula deve morar (`.claude/kb/` vs
`.claude/skills/` vs `spec/`). O restante deste arquivo documenta o case ShopAgent, que continua
sendo o projeto-base usado para validar cada novo conceito/template.

## Project Overview

Multi-agent e-commerce AI system built across 4 live nights (April 13-16, 2026) + 1 podcast.
Participants go from zero to a working ShopAgent: autonomous agents that query structured data (SQL)
and semantic data (vectors), with a conversational interface and professional frontend.

**Central Question:** *O que eu consigo fazer agora que nao conseguia antes?*

**Docker-First:** Days 1-3 run 100% local. Day 4 migrates to cloud — same architecture, different endpoint.

## Architecture: The Ledger + The Memory

```
+------------------+     +------------------+     +------------------+
|  DATA GENERATION |     |   AI / LLM       |     |   INTERFACE      |
|  ShadowTraffic   |     |   Claude         |     |   Chainlit       |
+--------+---------+     |   LlamaIndex     |     +--------+---------+
         |               |   LangChain      |              |
         v               |   CrewAI         |              v
+------------------+     +--------+---------+     +------------------+
|  STORAGE         |              |               |   QUALITY        |
|  Postgres        |              v               |   DeepEval       |
|  (The Ledger)    |     +------------------+     |   LangFuse       |
|  Qdrant          |<--->|   MCP Protocol   |     +------------------+
|  (The Memory)    |     +------------------+
+------------------+
```

**The Ledger (Supabase/Postgres):** Exact data — revenue, counts, averages, JOINs
**The Memory (Qdrant):** Meaning — complaints, sentiment, review themes via RAG

## 3-Agent Crew (Day 4)

| Agent | Role | Tool | Store |
|-------|------|------|-------|
| AnalystAgent | SQL data analyst | supabase_execute_sql | The Ledger |
| ResearchAgent | Customer experience researcher | qdrant_semantic_search | The Memory |
| ReporterAgent | Executive report writer | (synthesis only) | Both via context |

## Stack by Day

| Day | Theme | New Stack |
|-----|-------|-----------|
| 1 Mon | INGERIR | ShadowTraffic, Pydantic, Claude Code, Docker |
| 2 Tue | CONTEXTUALIZAR | LlamaIndex, Qdrant, Postgres, MCP |
| 3 Wed | AGENTE | LangChain, Chainlit, AgentSpec |
| 4 Thu | MULTI-AGENT | CrewAI, DeepEval, LangFuse, Cloud |

## Commands

```bash
cp .env.example .env                              # then set ANTHROPIC_API_KEY
cp gen/license.env.example gen/license.env        # ShadowTraffic license fields
cd gen && docker compose up                       # Postgres + Qdrant + ShadowTraffic
pip install -r src/requirements.txt               # master requirements (all days)
pytest src/                                       # tests (conftest.py at src/)
python -c "import yaml; yaml.safe_load(open('.claude/kb/_index.yaml', encoding='utf-8'))"  # KB registry check
```

## Directory Structure

```
gen/                 # Data generation: docker-compose, shadowtraffic.json, init.sql, data/reviews/reviews.jsonl
src/day1..day4/      # ShopAgent source per day (models, RAG, LangChain agent, CrewAI crew + api/frontends)
spec/                # AgentSpec sequences (Brainstorm → Ship)
prompts/             # Live-coding prompts per day + personal prompt library
presentation/        # HTML slide decks
learning/            # Raw lesson records (transcript.json + output.md) -- provenance of each KB domain
mapa-mental/         # Mind map viewer + data/*.json submaps (one per KB module)
LEARNING_CHARTER.md  # How lessons become KB vs skills vs specs -- read before adding course content
.claude/
  kb/                # KB domains -- registry: kb/_index.yaml (single source of truth for the list)
  agents/            # SubAgents by category -- definitions are the source of truth
  skills/            # Portable skills (invocable via /name)
  commands/          # Custom commands (core/, knowledge/, review/)
```

## Data Model (4 Entities)

| Entity | Store | Fields |
|--------|-------|--------|
| customers | Postgres | customer_id, name, email, city, state, segment |
| products | Postgres | product_id, name, category, price, brand |
| orders | Postgres | order_id, customer_id (FK), product_id (FK), qty, total, status, payment, created_at |
| reviews | JSONL→Qdrant | review_id, order_id (FK), rating, comment, sentiment |

## Conventions

- Python 3.11+ with type hints; all code production-ready (real imports, error handling)
- Environment-based URLs (localhost for local, cloud URLs via env vars)
- File naming: kebab-case
- KB files: concepts < 150 lines, patterns < 200 lines, quick-reference < 100 (limits in `_index.yaml`)
- KB for external tech: MCP validation before updates. KB from course lessons: `mcp_validated: null`
- Course lesson intake: follow `LEARNING_CHARTER.md` -- extend existing KB files/mind-map nodes
  before creating parallel ones; skills are extracted only on explicit request

## Security Boundaries

- Never read, print or commit `.env`, `license.env` or any `*.env` (only `*.env.example` is tracked)
- `learning/*/transcript.json` and the course source folder (`D:\Formacao AI DataEnginner\`) are
  read-only -- provenance, never edited
- Lesson intake touches `.claude/kb/`, `learning/`, `mapa-mental/` only -- not `src/` (ShopAgent)
- No destructive git (`reset --hard`, `push --force`, branch deletion) without explicit approval

## Git

- `origin` = `RafectosBR/AIDataEnginnerRafa` (own fork, push here) · `upstream` =
  `owshq-mec/semana-ai-data-engineer` (course repo, **fetch only, never push**)
- Branch per topic off `main`: `docs/...`, `feat/...`
- Conventional commits with scope: `feat(kb): ...`, `docs(kb): ...`, `feat(prompts): ...`
- Commit only when asked
