---
microservice: fleet-operation-brain
type: deployment-log
status: completed
mission_id: ECOSYSTEM-COHERENCE-HARDENING-2026-12-21
date: 2026-12-21
tags:
- '#service/fleet-operation-brain'
- '#type/deployment-log'
- '#state/active'
- '#zone/3-fleet'
- '#state/completed'
---

# 🚀 Deployment Log: ECOSYSTEM-COHERENCE-HARDENING-2026-12-21

## 📜 Overview
**Action**: Consolidation and correctness hardening pass eliminating false-green verification paths, configuration mutation side-effects, PostgreSQL multi-brain primary-key collisions, split-schema Doc-to-Code graph traversal gaps, Go/Python scaffolder lifecycle divergence, and cross-repo CI dispatch blind spots — modifying existing components strictly in place with zero new services or abstraction layers.
**Commander**: FleetCommander (`./fleet.sh audit --fleet` + `./fleet.sh sync-docs` + `./fleet.sh push --fleet` + `./fleet.sh vault-sync`)
**Target**: All 23 Fleet Repositories (`origin/develop`)

## 🛠️ Changes Executed
1. **Tier 0 (`05-Fleet-Operation`)**:
   - Upgraded `.github/workflows/master-ci.yml` (`Sync-ID: 2026-12-21-CI-008`): stripped global `FLEET_ACCESS_TOKEN` Git URL rewrites after dependency download (plus `if: always()` teardown), removed `|| true` on `sandbox-testing` dispatch (`curl --fail-with-body`), expanded dispatch to all non-sandbox code repos, and included exact triggering `"sha"` in `client_payload`.
   - Recorded this deployment log and archived prior deployment log via `archive.py`.
2. **Tier 2 (`microservice-toolbox`)**:
   - Aligned `AGENTS.md` Guideline 1 with `TODO.md`: executable `specs/test-vectors/*.json` continuously verifies the 4 core runtime SDKs (Go, Python, Rust, C++17), while VBA COM matrix expansion remains `[PLANNED]`.
3. **Tier 3 (`08-Squad-Agent`, `09-RAG-Engine`, `docker-deployment`, `obsidian-brain`)**:
   - `08-Squad-Agent`:
     - Injected `AppConfig` into `FleetCommander.main()` so `./fleet.sh git-status` and `./fleet.sh github-sync` decrypt `capabilities.squad_agent.github.token` (`ENC(...)`) for authenticated private-repo GitHub API queries.
     - Hardened `eval-agent` (`compute_eval_exit_code`, non-login toolchain `PATH`, `UNVERIFIED` unexecuted-test reporting) so failed tests, missing test suites, compliance violations, and file-cap breaches exit non-zero.
     - Integrated `SecretLeakAuditor` (source + config checks) as Gate 6 in `fleet_audit.py` (`./fleet.sh audit`).
     - Upgraded `switch_mode.py` to 2-phase `.tmp` + `fsync` + `os.replace` atomic writes with post-write verification and non-zero failure exit.
     - Upgraded `install_git_hooks.py` to preserve custom user hooks as `<hook>.local` (chained) and fail closed when `SQUAD_MAIN` is missing unless `BASTIEN_ALLOW_STANDALONE_COMMIT=1`; re-installed across all 23 repos.
     - Connected `OrchestratorAgent`'s `TaskDecomposer` to PostgreSQL `"09-RAG-Engine"` inbound graph edges (`graph_impact_status=verified|heuristic_only`) and eliminated spurious `pytest -q` commands on `.md`/`.yaml`-only tasks.
     - Aligned Go and Python scaffolder lifecycle contracts (`go_generator.py`: fail-fast `PublishWithLifecycle`, fatal error channel cancelling `lm.Wait` instead of goroutine `os.Exit(1)`; `python_generator.py`: `LifecycleManager`, `lm=lm`, FastAPI `lifespan` + `lm.execute_cleanups()`).
     - Removed `scenario_orchestrator.py` from `validate_compliance.py` exemptions.
   - `09-RAG-Engine`:
     - Migrated `codebase_nodes`, `codebase_edges`, `kms_nodes`, `kms_edges`, and `alignment_links` to composite `brain_id` primary keys idempotently across `code_engine/postgres_db.py`, `graph/postgres_db.py`, `alignment/postgres_alignment.py`, and `multi_tenant/atomic_flush.py`; scoped `CodebaseAnalyzer` memory structures by `brain_id`.
     - Added transactional `PostgresCodebaseDB.replace_file_graph()`, staged `index_single_file()` updates before mutation with rollback/error propagation, and purged stale graph records when files exceed 120 KiB or become excluded.
     - Added `go.mod` `module` prefix mapping and Go import-alias qualified symbol resolution (`go_parser.py`, `engine.py`).
     - Linked per-repo `PostgresGraphDB` `unified_nodes`/`unified_edges` views to `"09-RAG-Engine"` codebase tables with cross-schema `find_path` fallback (`graph_proxy.py`, `facade_factory.py`).
     - Added real PostgreSQL multi-brain isolation, rollback, and cross-schema pathfinding test in `tests/test_postgres_storage.py`.
   - `docker-deployment`:
     - Made `PreflightEngine.run()` strictly read-only by default (`auto_migrate=bool(opts.auto_fix)`) and made `param_inspector.audit_parameters()` preserve existing decryptable `ENC(...)` tokens in `native.yaml` when matching plaintext env vars (eliminating random RSA-OAEP git churn).
4. **Tier 4 (`sandbox-testing`)**:
   - Upgraded `.github/workflows/ci.yml` (`Sync-ID: 2026-12-21-SANDBOX-002`) to run `live-fleet-scenarios` on `push`/`pull_request` as well as dispatch, pin Go `1.25.8`, check out exact triggering commit SHAs, strip embedded tokens from `.git/config` before tests, and run `test_scenario_orchestrator.py`.
   - Hardened `03-Orchestration/scenario_orchestrator.py` in place (`shell=False`, hard non-zero failure on missing compose/implementation files, guaranteed `finally` teardown, full Bastien Python compliance), added `02-Scenarios/python/test_scenario_orchestrator.py`, and aligned `README.md` with actual `Makefile` targets.

## ✅ Verification Gates
- Strict Compliance (`validate-compliance --strict-imports --strict-lean`) on all 24 modified/created files: **ALL CLEAR**.
- `docker-deployment` Fleet Guard & Mode Config suite: **`95 passed, 0 failed`**.
- `08-Squad-Agent` pytest suite: **`205 passed, 0 failed`**.
- `09-RAG-Engine` Zone-1 + Live PostgreSQL suite: **`157 passed` + `8 passed` live PostgreSQL (`test_postgres_storage.py`), `0 skipped, 0 failed`** (`165` total).
- `sandbox-testing` Python scenarios (`scaffolding_scenario_test.py` + `test_scenario_orchestrator.py`): **`3 passed, 0 failed`**.
- Unified 6-Gate Fleet Audit (`./fleet.sh audit --fleet` incl. Gate 6 `secret_leakage`): **PASS (`0` blocking errors)**.
- `FleetCommander`: `./fleet.sh sync-docs` + `ensure-frontmatter --check-all` + `./fleet.sh push --fleet` + `./fleet.sh vault-sync` + authenticated `./fleet.sh git-status --no-wait-ci`.
