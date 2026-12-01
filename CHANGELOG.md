# Changelog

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
