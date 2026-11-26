# ADR 0011: Organizational Structure & Operating Model Topology Dimension

## Status
Accepted

## Context
Through Phases 1–8.9, the Enterprise Value Chain Modeling Engine established a composable five-profile industry taxonomy (`core`, `manufacturing`, `professional_services`, `healthcare`, `financial_services`), eleven lifecycles, dual RACI/DACI governance enforcement, IT asset topology, and scenario disruption simulation.

However, the current engine treats organizational structure as **structurally flat**:
- Roles carry a free-text `department` string and prose `Reports To`, with no formal organizational unit hierarchy, reporting edges, or delegation-of-authority topology.
- Governance analysis (SoD, Single Approver, Key-Person Risk) and disruption simulations implicitly assume a single, flat functional enterprise.
- In Enterprise Architecture practice (TOGAF Operating Model, Ross/Weill/Robertson *Enterprise Architecture as Strategy*, Galbraith Star Model), two enterprises in the **exact same industry profile** exhibit fundamentally different governance bottlenecks, escalation latencies, coordination overhead, IT-alignment gaps, and outage blast radii depending on their **organizational structure archetype**:
  - **Top-Down (Centralized Hierarchy)**: Tight corporate command, centralized shared services and approval authority, low unit cost via standardization, but high escalation latency and 100% single-point blast radius.
  - **Matrix (Dual-Reporting Functional × Business Line)**: Dual solid-line and dotted-line authority across functional Centers of Excellence and regional/client business lines, balancing specialization with delivery agility at the cost of higher consensus friction and split-line decision tension.
  - **Hub-and-Spoke (Federated Operating Model)**: Corporate Hub sets policies, standards, and statutory consolidation (`control_policy`, `R2R`), while autonomous Regional/BU Spokes own local execution and elevated local approval limits — containing spoke outage blast radii ($1/N$) while introducing unit-cost duplication and IT fragmentation risk.
  - **Hybrid (Core Centralized Hub + Federated/Matrix Edge)**: The predominant modern enterprise operating model — Global Business Services (GBS) centralizes back-office financial/HR/procurement spines (`S2P`, `R2R`, `H2R`), federated operational spokes run site/plant/clinical execution (`P2M`, `O2C`, `P2D`), and matrix pods run commercial/advisory delivery (`L2C`, `E2C`).

Crucially, organizational structure must **not** multiply industry profiles (e.g., avoiding `manufacturing_matrix`, `manufacturing_hub_spoke`), nor be reduced to a static metadata tag that ignores lifecycle-level variation.

## Decision
We introduce **Organizational Structure & Operating Model Topology** as an **orthogonal, composable dimension** layered dynamically onto any industry profile:

### 1. First-Class Organizational Archetype Catalog (`org_models/`)
- Validated by [`schema/org_structure.schema.json`](../../schema/org_structure.schema.json).
- Four canonical enterprise archetypes ship out of the box:
  - `org_models/top_down.json` — **Top-Down Centralized Hierarchy**
  - `org_models/matrix.json` — **Matrix Dual-Reporting Organization**
  - `org_models/hub_spoke.json` — **Hub-and-Spoke Federated Model**
  - `org_models/hybrid.json` — **Hybrid Operating Model (Centralized GBS Core + Federated/Matrix Edge)**
- Each archetype defines:
  - **`org_units`**: Archetypal structural tiers (`corporate_hub`, `shared_services_hub`, `functional_dept`, `regional_spoke`, `delivery_pod`, `external`) with `parent_unit` (solid line), optional `dotted_line_unit` (matrix secondary line), `decision_autonomy` (`low` | `medium` | `high`), `default_approval_limit_multiplier` (Delegation of Authority scaling), and `unit_count` (structural replication factor for blast-radius scoping).
  - **`role_unit_mappings`**: Deterministic resolution mapping enterprise roles (by explicit role frontmatter `org_unit`, explicit role ID override, or department/keyword rule) to a primary `org_unit` and optional `secondary_org_unit`.
  - **`lifecycle_governance`**: Per-lifecycle operating mode (`centralized`, `matrix`, `federated`, `hub_governed`), enabling genuine **Hybrid** models across lifecycles.
  - **`asset_scope_expectations`**: Expected IT deployment scope (`centralized_hub`, `federated_spoke`, `hybrid`) for automated IT-to-Operating-Model alignment diagnostics.
  - **`structural_parameters`**: Transparent, graph-derived structural overhead parameters (`cross_unit_handoff_hours`, `dotted_line_coordination_hours`, `escalation_hop_hours`, `coordination_cost_per_handoff_usd`, `replicated_unit_cost_factor`) rather than opaque global multipliers.

### 2. Backwards-Compatible Role & Asset Schema Extensions
- Role frontmatter (`roles/*.md`) accepts optional `org_unit`, `secondary_org_unit`, and `reports_to` fields; existing roles without them resolve cleanly via the active archetype's mapping rules.
- Asset schema (`schema/asset_hierarchy.schema.json`) accepts optional `deployment_scope` (`centralized_hub` | `federated_spoke` | `hybrid`) and `owner_org_unit`.

### 3. Structural EA Analytics Engine (`tools/vcm_org.py`)
Computes graph-derived organizational diagnostics for any `(profile, org_model)` pair:
1. **Cross-Boundary Handoff Count**: Process flow edges (`feeds_into`, `triggers`) where the executing `Responsible (R)` role transitions across distinct internal `org_units`.
2. **Matrix Dual-Reporting Tension Index**: Steps where `R`/`A` carry dotted-line reporting, `R` and `A` sit in competing branches, or `C` roles span multiple external internal units.
3. **Centralization Index**: Percentage of internal DACI `Approver (A)` authorities concentrated in `corporate_hub` or `shared_services_hub` units.
4. **Delegation Escalation Depth**: Steps whose `approval_threshold_usd` exceeds the Accountable role's topology-adjusted effective limit (`approval_limit_usd * default_approval_limit_multiplier`), requiring hierarchy hops up `parent_unit` chains.
5. **IT-Org Alignment Diagnostics**: Flags structural mismatches between IT asset deployment scopes and the owning org units (e.g., federated spokes bottlenecked on a single rigid Hub platform, or centralized corporate close depending on fragmented spoke systems).
6. **Blast Radius Containment**: Calculates enterprise exposure percentage during disruption shocks based on whether disrupted steps/assets sit in a singleton Hub (`unit_count = 1` → 100% blast radius) versus a federated Spoke (`unit_count = N` → localized `1/N` share unless a Hub dependency is impacted).

### 4. Tooling & Interactive Visualizer Integration
- **`tools/validate_and_build.py`**: Accepts optional `--org-model <id>` (defaults to `hybrid` for compiled org analytics while keeping baseline profile compilation 100% backwards compatible). Validates all `org_models/*.json` against `schema/org_structure.schema.json`, embeds computed org-topology analysis for all archetypes into `knowledge_graph.json`, and appends organizational topology context to LLM context packs.
- **`tools/export_diagram.py`**: Generates `diagram_org_topology.mmd` and `diagram_org_analysis.md`, and injects all four archetype analyses into `index/<profile>/value_chain_visualizer.html`.
- **`templates/visualizer_template.html`**: Adds an interactive **🏢 Org Structure & Topology** tab featuring live switching across `Top-Down`, `Matrix`, `Hub-and-Spoke`, and `Hybrid`, a side-by-side 4-archetype EA comparison matrix, a live Mermaid Org Topology diagram, IT-Org Alignment alerts, and topology-aware Scenario Stress-Test comparison.
- **`tools/simulate_scenario.py`**: Preserves exact baseline output when invoked without flags, and adds `--org-model <id>` and `--compare-org-models` to quantify lead time, coordination cost, escalation latency, and blast radius across organizational structures.

## Consequences
- **Positive**:
  - Unlocks operating-model A/B analysis, Shared Services / GBS business cases, M&A hub-vs-spoke integration modeling, and IT-org alignment diagnostics across all 5 industry profiles without duplicating a single industry file.
  - Enriches LLM context packs with concrete organizational governance context.
  - Preserves 100% backwards compatibility with all existing profiles, schemas, and tests.
- **Trade-offs**:
  - Introduces a new `org_models/` top-level catalog and `schema/org_structure.schema.json` to maintain alongside `profiles/`.
  - Structural latency and cost estimates remain deterministic analytical approximations until calibrated with empirical event logs in Phase 10 (Process Mining).
