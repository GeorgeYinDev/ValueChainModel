---
name: value-chain-ea-modeling
description: >-
  Enterprise Architecture modeling, governance validation, organizational structure
  topology analysis, and quantitative disruption simulation for the Enterprise Value
  Chain Modeling Engine. Use when authoring or customizing industry profiles, process
  steps, RACI/DACI roles, IT assets, YAML patches, organizational archetypes
  (top_down, matrix, hub_spoke, hybrid), or disruption scenarios.
---

# Enterprise Value Chain EA Modeling Skill

Use this runbook whenever extending, auditing, visualizing, or simulating operating models in this repository.

## Core Architectural Model

The engine composes two orthogonal dimensions:
1. **Industry Profile Overlays (`profiles/`)**:
   - `core` (`S2P`, `R2R`, `H2R`) — industry-agnostic back-office spine (must always compile standalone).
   - `manufacturing` (`P2M`, `O2C`), `professional_services` (`L2C`, `E2C`), `healthcare` (`P2D`, `RCM`), `financial_services` (`C2A`, `L2S`) — each extends `core`.
2. **Organizational Structure Topology (`org_models/`)**:
   - `top_down`, `matrix`, `hub_spoke`, `hybrid` — validated by `schema/org_structure.schema.json` and analyzed by `tools/vcm_org.py`.

## Mandatory Governance Invariants

Before concluding any model edit, ensure all invariants hold:
1. **Schema Compliance**: Elements (`schema/value_chain_element.schema.json`), assets (`schema/asset_hierarchy.schema.json`), lifecycles (`schema/lifecycle_manifest.schema.json`), scenarios (`schema/scenario_simulation.schema.json`), profiles (`schema/profile_manifest.schema.json`), patches (`schema/profile_patch.schema.json`), and org models (`schema/org_structure.schema.json`).
2. **Single Approver Rule**: `|raci.accountable| <= 1` and `|daci.approver| <= 1`.
3. **Segregation of Duties (SoD)**: `Responsible ∩ Accountable == ∅` unless an explicit `compensating_control` string is declared.
4. **Threshold Reconciliation**: Accountable role's `approval_limit_usd >= step.attributes.approval_threshold_usd`.
5. **Layer Isolation & Overrides**: Never duplicate `core` files into child profiles; use `overrides: core` for intentional replacements or `patches/*.yaml` for non-destructive edge additions.
6. **Three-Tier LOD Body**: Every process step must include Tier 1 (Executive), Tier 2 (Operational / RACI / DACI), and Tier 3 (Systems Math & Queueing).
7. **ADR First**: New lifecycles or architectural dimensions require an ADR in `docs/decisions/`.

## Standard Workflows

### 1. Authoring or Extending an Industry Profile
- Scaffold a new overlay:
  ```bash
  uv run tools/new_profile.py <profile_id> --extends <parent_profile> --name "<Display Name>"
  ```
- Import a Browser Designer Studio bundle (`.vcm.json`):
  ```bash
  uv run tools/import_custom_profile.py path/to/bundle.vcm.json
  ```
- Copy boilerplates from `templates/` (`element_template.md`, `role_template.md`, `asset_template.md`, `lifecycle_template.json`, `scenario_template.json`).

### 2. Organizational Structure Topology Analysis
- Build any profile with a specific organizational structure archetype (`top_down`, `matrix`, `hub_spoke`, `hybrid`):
  ```bash
  uv run tools/validate_and_build.py --profile <profile_id> --org-model <org_model_id>
  ```
- Inspect compiled EA diagnostics:
  - `index/<profile>/diagram_org_analysis.md` (4-archetype comparison: Cross-Unit Handoffs, Matrix Tension, Centralization Index, DoA Escalations, Single-Point Hub Exposure, IT-Org Alignment)
  - `index/<profile>/diagram_org_topology.mmd` (Mermaid unit hierarchy & handoff traffic)
  - `index/<profile>/value_chain_visualizer.html` (`🏢 Org Topology` tab & Org Structure Lens in Scenario Stress-Test)

### 3. Quantitative Disruption & Blast-Radius Simulation
- Run baseline disruption report:
  ```bash
  uv run tools/simulate_scenario.py --profile <profile_id> <scenario_id>
  ```
- Compare resilience and blast-radius containment across all 4 organizational structures:
  ```bash
  uv run tools/simulate_scenario.py --profile <profile_id> --compare-org-models <scenario_id>
  ```

## Mandatory Verification Gate

Always run before finishing or committing:
```bash
uv run ruff check tools/ tests/
uv run tools/validate_and_build.py --profile ALL
uv run tools/validate_and_build.py --profile core
uv run pytest
```

## Key References
- Architecture specs: `docs/architecture/enterprise-value-chain-architecture.md`, `docs/architecture/governance-raci-daci.md`
- Authoring & simulation guides: `docs/guides/authoring-elements-and-lifecycles.md`, `docs/guides/quantitative-scenario-simulation.md`
- CLI reference: `docs/reference/cli-tooling-reference.md`
- Organizational topology ADR: `docs/decisions/0011-organizational-structure-topology-dimension.md`
