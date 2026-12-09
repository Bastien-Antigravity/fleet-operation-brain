---
microservice: fleet-operation
type: session-state
status: active
last-updated: 2026-09-16
Mission-ID: FLEET-OPERATION-AUDIT-2026-09-16
tags:
- '#zone/3-fleet'
- '#service/fleet-operation'
- '#type/session-state'
- '#state/active'
---

# 🚢 Fleet Operation - AI Session & State

## 🎯 Active Status
- **Current Mission**: Orchestration control, inventory Single Source of Truth (SSoT) management, and multi-mode deployment support.
- **Inventory Single Source of Truth**: Master `00-Repo-Control/inventory.json` defines all 31 fleet repositories, classifications, `is_core` tags, and `modes` arrays (`local`, `docker`, `production`).
- **Mode Symlinks**: `docker-deployment/modes/*/inventory.json` are authoritative symlinks pointing directly to `00-Repo-Control/inventory.json`.
- **Inventory Builder**: `00-Repo-Control/build-inventory.py` automatically preserves manual attributes and updates the master inventory.

## 2026-12-09 — Deterministic `master-ci.yml` & Lockfile-Exact `master-docker-publish.yml`
- Unified `master-ci.yml` C++ discovery and `CPP Tests` execution onto the identical `discover_cpp_dirs` `-maxdepth 4` predicate, added `actions/cache@v4` on `~/.bastien/lib` + commit-pinned `fleet-ffi.lock` CGO library compilation, and enforced `cargo test --locked` whenever `Cargo.lock` exists.
- Updated `master-docker-publish.yml` pre-build gate to reject floating `git clone -b develop/main/master` and `go work init` in `Dockerfile`s, removed unused `FLEET_SYNC_SHA`, and wired `secrets: fleet_token=${{ secrets.FLEET_ACCESS_TOKEN }}`.

## 2026-12-09 (CI Hotfix) — Stale CGO Header Cache Guard
- Hardened `master-ci.yml` (`Sync-ID: 2026-12-09-CI-004`) `build_pinned_ffi` cache check so cached `~/.bastien/lib/*.h` headers containing legacy relative `../../src/cgo_bridge/` includes are automatically rebuilt.
