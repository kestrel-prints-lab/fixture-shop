# fixture-shop

A small, ordinary multi-service shop used as a **test fixture** for an
internal, read-only architecture-inventory tool (Phase A). It contains no
vulnerable code and is not meant to be run against.

| Folder | Stack | Built by |
|---|---|---|
| `services/orders/` | Python FastAPI, uses `libs/common` | Cloud Build trigger, repo-root context, `vcs.path` label |
| `services/payments/` | Node Express | Cloud Build trigger, context `services/payments` |
| `services/reports/` | Python FastAPI, routes registered in a loop | Cloud Build trigger |
| `services/enricher/` | Python FastAPI, one pipeline stage | Cloud Build trigger |
| `services/search/` | Node Express | GitHub Actions, pinned matrix (`build-search.yml`) |
| `services/inventory/` | Node Express | GitHub Actions, discovered matrix (`build-discovered.yml`) |
| `services/legacy/` | Python stdlib | Pushed by hand, no provenance |
| `libs/common/` | Shared Python package | — |

Licence: MIT.
