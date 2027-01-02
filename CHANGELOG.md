# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

### Changed
- `POST /api/v1/executions/{id}/run` now loads the owning agent and reports its identity
  (`agent_id`, `agent_name`, `agent_version`) plus the original `input` in `output_payload`.
- Start/finish execution log entries now carry `details` with agent id/name/version.

### Added
- `test_run_execution_reports_agent_identity` covering agent-aware run output and log details.

### Verified
- `backend`: 27/27 tests pass (14 execution, 11 agent, 2 health).


## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.1 — work-in-progress checkpoint

### Added
- `log_metadata` field to execution logs model, schema, and API
- `log_metadata` column (JSON, nullable) to `execution_logs` table
- `log_metadata` field handling in `add_execution_log` and `run_execution` endpoints

### Fixed
- `test_add_execution_log` now passes with `log_metadata` field support
- All 13 execution CRUD tests pass, all 11 agent CRUD tests pass

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

### Fixed
- Fixed test_list_executions_with_status_filter to use ExecutionStatus.PENDING.value instead of enum member directly, enabling proper status filtering.
- All 13 execution CRUD tests now pass.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

All notable changes to this project will be documented in this file.

## [0.1.0] - 2026-10-29

### Added
- Initial project structure with FastAPI backend and React frontend
- Docker Compose setup for local development
- Health check endpoint at `/api/v1/health`
- Basic dashboard UI with navigation
- PostgreSQL database integration with SQLAlchemy

## [0.1.1] - 2026-11-02

### Added
- Verified backend tests pass (health endpoint, root endpoint)
- Verified frontend builds successfully
- Confirmed project structure matches PLAN.md specification

### Fixed
- Updated STATUS.md to reflect verified working state
