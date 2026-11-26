# Enterprise Organizational Structure & Operating Model Analysis [Discrete Manufacturing]

> **Active Baseline Archetype**: `hybrid` — **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)**

## 1. Cross-Archetype Operating Model Comparison

| Org Structure Archetype | Cross-Unit Handoffs | Matrix Tension | Centralization (Hub DACI A) | DoA Escalations | Single-Point Hub Exposure | IT-Org Warnings | Structural Overhead (Hrs / Cost) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Top-Down Centralized Hierarchy** (`top_down`) | 17 (53.1%) | 2 (6.7%) | 100.0% | 7 (7 hops) | 100.0% | 0 | +67.5h / +$136 |
| **Matrix Dual-Reporting Organization** (`matrix`) | 14 (43.8%) | 18 (60.0%) | 66.7% | 0 (0 hops) | 66.7% | 2 | +91.0h / +$196 |
| **Hub-and-Spoke Federated Model** (`hub_spoke`) | 12 (37.5%) | 2 (6.7%) | 33.3% | 0 (0 hops) | 33.3% | 1 | +13.0h / +$120 |
| **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)** (`hybrid`) ⭐ | 15 (46.9%) | 6 (20.0%) | 60.0% | 0 (0 hops) | 66.7% | 0 | +27.0h / +$135 |

---

## 2. Active Archetype Detail: Hybrid Operating Model (GBS Core + Federated/Matrix Edge) (`hybrid`)

Modern enterprise hybrid model combining a Centralized Global Business Services (GBS) hub for scale-sensitive back-office spines (S2P, R2R, H2R, RCM), Federated Operational Spokes for site-specific execution (P2M, O2C, P2D), and Matrix Commercial/Delivery Pods for client-facing agility (L2C, E2C, C2A/L2S).

### Organizational Units & Governance Footprint

| Org Unit | Tier | Autonomy | Units | DoA Mult. | Assigned Roles | R-Steps | DACI Approvals |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Corporate HQ & Enterprise Risk Governance** (`org_corp_hq`) | `corporate_hub` | `high` | 1 | 1.00x | 4 | 3 | 10 |
| **Global Business Services (GBS) Hub** (`org_gbs_shared_services`) | `shared_services_hub` | `medium` | 1 | 0.90x | 9 | 17 | 8 |
| **Federated Operational Spokes (Plants / Hospitals / Branches)** (`org_regional_ops_spokes`) | `regional_spoke` | `high` | 4 | 1.25x | 7 | 9 | 11 |
| **Commercial & Client Delivery Pods (Matrix Edge)** (`org_commercial_matrix_pods`) | `delivery_pod` | `high` | 3 | 1.15x | 1 | 1 | 1 |
| **External Counterparties & Clients** (`org_external_partners`) | `external` | `high` | 1 | 1.00x | 2 | 0 | 0 |

### IT-to-Operating-Model Alignment Diagnostics

- ℹ️ **Shared Enterprise Spine Dependency** (`asset_erp_system`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_erp_system'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.
- ℹ️ **Shared Enterprise Spine Dependency** (`asset_hcm_platform`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_hcm_platform'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.