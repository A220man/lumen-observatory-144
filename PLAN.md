# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

agent-execution

## Roadmap

### project-setup — Project Setup & Skeleton

Status: done

Acceptance:
- FastAPI backend runs with health endpoint
- React frontend builds and serves
- Docker compose works for local development
- Basic project structure with backend/frontend separation

Implementation: `backend/app/main.py`, `backend/app/core/config.py`, `backend/app/db/session.py`, `backend/app/db/base.py`, `backend/app/api/__init__.py`, `frontend/src/main.tsx`, `frontend/src/App.tsx`, `frontend/src/components/Layout.tsx`, `frontend/src/pages/Dashboard.tsx`, `docker-compose.yml`

Tests: `backend: health endpoint returns 200`, `frontend: npm run build succeeds`

### agent-registry — Agent Registry API

Status: done

Acceptance:
- CRUD endpoints for agents
- Agent metadata storage (name, description, version, config)
- List/filter agents

Implementation: `backend/app/models/agent.py`, `backend/app/schemas/agent.py`, `backend/app/api/agents.py`, `backend/app/api/__init__.py`, `backend/app/db/__init__.py`, `backend/tests/test_agents.py`, `backend/tests/conftest.py`

Tests: `backend: all 11 agent CRUD tests pass`

### agent-execution — Agent Execution Engine

Status: done

Acceptance:
- Run agent with input payload
- Stream execution logs
- Track execution status/history

Implementation: `backend/app/models/execution.py`, `backend/app/schemas/execution.py`, `backend/app/api/executions.py`, `backend/app/api/__init__.py`, `backend/app/db/__init__.py`, `backend/app/models/__init__.py`

Tests: `backend: all 14 execution tests pass (incl. agent-identity run test)`

### workspace-management — Workspace & Project Management

Status: planned

Acceptance:
- Create/list workspaces
- Projects within workspaces
- Agent assignments to projects

### ui-dashboard — Dashboard UI

Status: planned

Acceptance:
- Agent list view
- Execution history view
- Workspace/project navigation

