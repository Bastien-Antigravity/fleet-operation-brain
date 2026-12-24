---
microservice: fleet-operation-brain
type: deployment-log
status: completed
mission_id: ECOSYSTEM-STABILIZATION-2026-12-22
date: 2026-12-22
tags:
- '#service/fleet-operation-brain'
- '#type/deployment-log'
- '#state/active'
- '#zone/3-fleet'
- '#state/completed'
---

# 🚀 Deployment Log: ECOSYSTEM-STABILIZATION-2026-12-22

## 📜 Overview
**Action**: Ecosystem stabilization and blind-spot hardening across multi-brain RAG seed schemas, watchdog daemon binary/Git-HEAD drift detection, Python `TeleClient` reconnect storm suppression, `notif-server` Telegram HTTP `429` `retry_after` + high-watermark burst coalescing, Rule-of-Three gRPC TLS credential promotion into `microservice-toolbox`, unmounted-repository mirror warning aggregation, `HOLLOW_TEST` elimination, and `FleetCommander` exclusive multi-session workspace locking + `--staged-only` commits.
**Commander**: FleetCommander (`./fleet.sh audit --fleet` + `ensure-frontmatter --check-all` + `./fleet.sh push --fleet` + `./fleet.sh sync-deps --fleet` + `./fleet.sh vault-sync` + `./fleet.sh git-status`)
**Target**: All 23 Fleet Repositories (`origin/develop`)

## 🛠️ Changes Executed
1. **Tier 0 (`05-Fleet-Operation`)**:
   - Recorded this deployment log (`LOG-2026-12-22-Ecosystem-Stabilization-And-Blind-Spot-Hardening.md`) and archived the previous log (`LOG-2026-12-21-...`) via `archive.py`.
2. **Tier 2 (`microservice-toolbox`, `universal-logger`)**:
   - `microservice-toolbox`:
     - Fixed Python `TeleClient` (`python/microservice_toolbox/teleremote/client.py`) so failed lazy-stream handshakes propagate before logging registration, emit zero false `ERROR` logs on transient `UNAVAILABLE` backends, degrade mid-stream `push_menu_update` write errors to `WARNING`, and throttle repeated reconnect warnings; added `python/tests/test_teleclient_reconnect.py`.
     - Promoted `HasProvisionedTLSKeypair`, `ResolveAppConfigTLSPolicy`, and `NewAppConfigServerCredentialsOption` into `go/pkg/network/tls.go` (plus tests in `go/pkg/network/tls_test.go`), resolving the `grpc_auto_hello_mtls` Rule-of-Three promotion candidate.
   - `universal-logger`:
     - Added explicit assertions to `unilog/python/test_unilog.py` (`test_basic_logging`, `test_metadata`) and `unilog/python/test_async_logging.py` (`test_async_caller_metadata`), eliminating Python `HOLLOW_TEST` advisories.
3. **Tier 3 (`08-Squad-Agent`, `09-RAG-Engine`, `config-server`, `notif-server`, `watchdog-agent`, `docker-deployment`, `obsidian-brain`)**:
   - `09-RAG-Engine`:
     - Aligned `SeedService` (`src/services/seed/seed_service.py`) and `_RAG_SQL_DDL` (`src/rest/contracts.py`) with multi-brain `brain_id` columns, idempotent composite primary key upgrades (`(brain_id, code_id, doc_id)`, `(brain_id, id)`, `(brain_id, source, target, type)`), and matching `ON CONFLICT (brain_id, ...)` upserts; added `TestSeedServiceMultiBrainSchema` in `tests/test_seed_service.py`.
     - Aggregated Safety Rule 2 unmounted-repository warnings in `CodeDocSynchronizer` (`src/services/alignment/synchronizer.py`) to 1 summary warning per unmounted repository per sync pass while preserving all mirrors; added `test_mount_guard_aggregates_warning_once_per_unmounted_repo`.
   - `watchdog-agent`:
     - Added pure-filesystem, TOCTOU-free binary/entrypoint mtime and Git `HEAD` (including submodule `gitdir:` pointers) drift detection in `src/supervisor/drift.go`, wired launch snapshots into `types.go` / `runner.go`, and exposed `started_at`, `git_head`, `stale_code`, and `stale_reason` on `GET /api/v1/status` (`models/status.go`, `core/controller.go`); added `TestDetectServiceDrift_BinaryMtimeAndGitHead`.
   - `notif-server`:
     - Updated `src/notifiers/telegram.go` to parse HTTP `429` `Retry-After` headers and Telegram JSON `parameters.retry_after` (capped at `15s`) + `TestTelegramNotifier_429HonorsRetryAfter`.
     - Added high-watermark (`>= 60` queued) `coalesceQueuedBurst` deduplication (`(xN)`, preserving attachments & `FALLBACK` via carryover) and atomic 5s drop-warning throttling in `src/core/worker_pool.go` / `notifier.go` + `TestCoalesceQueuedBurst_DeduplicatesAndPreservesAttachments`.
     - Adopted `network.ResolveAppConfigTLSPolicy` and `network.NewAppConfigServerCredentialsOption` in `src/server/server.go`.
   - `config-server`:
     - Adopted `toolbox_network.NewAppConfigServerCredentialsOption` in `src/grpc_control/grpc_service.go`, eliminating duplicate TLS keypair/policy setup.
   - `08-Squad-Agent`:
     - Added `FleetWorkspaceLock` (`src/fleet/workspace_lock.py`) for exclusive non-blocking OS locking around mutating `FleetCommander` actions (`push`, `sync`, `sync-deps`, `vault-sync`), and added `--staged-only` commit isolation in `src/fleet/fleet_commander.py` + tests in `tests/test_fleet_commander_topology.py`.
   - `docker-deployment`:
     - Wired live watchdog stale-daemon warnings into `run_status()` and `compile_native()` (`scripts/operations.py`) and forwarded `--staged-only` on `./fleet.sh push` (`scripts/fleet.py`).
4. **Tier 4 (`sandbox-testing`)**:
   - Added deterministic assertion in `02-Scenarios/go/test_job.py` while preserving stdout output, eliminating the final `HOLLOW_TEST` advisory.

## ✅ Verification Gates
- `09-RAG-Engine` pytest suite: **`161 passed, 8 skipped`** (`14/14` `test_seed_service.py`, `18/18` `test_codedoc_preservation.py`).
- `08-Squad-Agent` pytest suite: **`209 passed`** (`15/15` `test_fleet_commander_topology.py`).
- `docker-deployment` unittest suite: **`96 passed`**.
- `microservice-toolbox` Go (`GOWORK=off go test -race ./go/pkg/network/...`) & Python (`13/13` `teleremote` tests): **PASS**.
- `watchdog-agent`, `notif-server`, `config-server` Go `-race` tests & `universal-logger` Python (`7/7`): **PASS**.
- Unified 6-Gate Fleet Audit (`./fleet.sh audit --fleet` across 16 code repos): **PASS (`0` blocking errors, `0` `HOLLOW_TEST`, `0` `TEST_REMOVAL_REGRESSION`, `0` `TOOLBOX_PROMOTION_CANDIDATE`)**.
- Frontmatter & FleetCommander dry-run (`ensure-frontmatter --check-all` + `./fleet.sh push --fleet --dry-run`): **ALL CLEAR**.
