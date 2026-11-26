# Enterprise Organizational Structure & Operating Model Analysis [Healthcare Provider & Clinical Systems]

> **Active Baseline Archetype**: `hybrid` — **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)**

## 1. Cross-Archetype Operating Model Comparison

| Org Structure Archetype | Cross-Unit Handoffs | Matrix Tension | Centralization (Hub DACI A) | DoA Escalations | Single-Point Hub Exposure | IT-Org Warnings | Structural Overhead (Hrs / Cost) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Top-Down Centralized Hierarchy** (`top_down`) | 16 (55.2%) | 2 (6.7%) | 100.0% | 11 (11 hops) | 100.0% | 0 | +90.0h / +$128 |
| **Matrix Dual-Reporting Organization** (`matrix`) | 10 (34.5%) | 20 (66.7%) | 76.7% | 0 (0 hops) | 64.3% | 2 | +90.0h / +$140 |
| **Hub-and-Spoke Federated Model** (`hub_spoke`) | 11 (37.9%) | 2 (6.7%) | 40.0% | 0 (0 hops) | 28.6% | 1 | +12.0h / +$110 |
| **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)** (`hybrid`) ⭐ | 14 (48.3%) | 7 (23.3%) | 85.2% | 0 (0 hops) | 82.1% | 0 | +27.3h / +$126 |

---

## 2. Active Archetype Detail: Hybrid Operating Model (GBS Core + Federated/Matrix Edge) (`hybrid`)

Modern enterprise hybrid model combining a Centralized Global Business Services (GBS) hub for scale-sensitive back-office spines (S2P, R2R, H2R, RCM), Federated Operational Spokes for site-specific execution (P2M, O2C, P2D), and Matrix Commercial/Delivery Pods for client-facing agility (L2C, E2C, C2A/L2S).

### Organizational Units & Governance Footprint

| Org Unit | Tier | Autonomy | Units | DoA Mult. | Assigned Roles | R-Steps | DACI Approvals |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Corporate HQ & Enterprise Risk Governance** (`org_corp_hq`) | `corporate_hub` | `high` | 1 | 1.00x | 5 | 2 | 8 |
| **Global Business Services (GBS) Hub** (`org_gbs_shared_services`) | `shared_services_hub` | `medium` | 1 | 0.90x | 10 | 18 | 15 |
| **Federated Operational Spokes (Plants / Hospitals / Branches)** (`org_regional_ops_spokes`) | `regional_spoke` | `high` | 4 | 1.25x | 3 | 8 | 4 |
| **Commercial & Client Delivery Pods (Matrix Edge)** (`org_commercial_matrix_pods`) | `delivery_pod` | `high` | 3 | 1.15x | 1 | 0 | 0 |
| **External Counterparties & Clients** (`org_external_partners`) | `external` | `high` | 1 | 1.00x | 5 | 2 | 3 |

### IT-to-Operating-Model Alignment Diagnostics

- ℹ️ **Shared Enterprise Spine Dependency** (`asset_hcm_platform`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_hcm_platform'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.
- ℹ️ **Shared Enterprise Spine Dependency** (`asset_rcm_clearinghouse`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_rcm_clearinghouse'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.