# productservices

## Purpose

Optional adapters for external services that are not part of the core product.

## Simulation

The course project adds a Python/pandapower service for a fixed AC power-flow case. Core calls it over private HTTP. The service builds a fresh network for each calculation and does not use a database. See the [simulation guide](../simulation/README.md) for the case, validation, and container entry point.

## Other adapters

The scope was reduced during the refactoring:

| Candidate | Decision |
| --- | --- |
| Update checks (platform / edge / agent version lookup) | **Dropped.** The outbound update adapter (`service/update`, `UpdateMessage`, `RestClient.checkUpdates`, `GET /api/admin/updates`) was deleted from `core`. |
| Marketplace adapter | **Dropped.** No source existed; nothing is planned. |
| IoT Hub | **Stays in `core`** (`com.sconnect.server.service.iot_hub`). |
| AI services | **Stays in `core`** (`com.sconnect.server.service.ai`). |
| Analytics / cloud adapter | Not implemented. Add it here if it is ever needed. |

## Boundaries

- No commercial license validation.
- No local license subscription, quota, or white-label gating.
- Failures return explicit errors; there is no degraded mode.
