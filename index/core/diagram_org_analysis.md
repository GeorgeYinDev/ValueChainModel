# Enterprise Organizational Structure & Operating Model Analysis [Core Enterprise Architecture]

> **Active Baseline Archetype**: `hybrid` — **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)**

## 1. Cross-Archetype Operating Model Comparison

| Org Structure Archetype | Cross-Unit Handoffs | Matrix Tension | Centralization (Hub DACI A) | DoA Escalations | Single-Point Hub Exposure | IT-Org Warnings | Structural Overhead (Hrs / Cost) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Top-Down Centralized Hierarchy** (`top_down`) | 11 (57.9%) | 2 (10.5%) | 100.0% | 5 (5 hops) | 100.0% | 0 | +46.5h / +$88 |
| **Matrix Dual-Reporting Organization** (`matrix`) | 6 (31.6%) | 10 (52.6%) | 78.9% | 0 (0 hops) | 78.9% | 1 | +47.0h / +$84 |
| **Hub-and-Spoke Federated Model** (`hub_spoke`) | 7 (36.8%) | 2 (10.5%) | 36.8% | 0 (0 hops) | 36.8% | 1 | +8.0h / +$70 |
| **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)** (`hybrid`) ⭐ | 9 (47.4%) | 4 (21.1%) | 78.9% | 0 (0 hops) | 89.5% | 0 | +16.8h / +$81 |

---

## 2. Active Archetype Detail: Hybrid Operating Model (GBS Core + Federated/Matrix Edge) (`hybrid`)

Modern enterprise hybrid model combining a Centralized Global Business Services (GBS) hub for scale-sensitive back-office spines (S2P, R2R, H2R, RCM), Federated Operational Spokes for site-specific execution (P2M, O2C, P2D), and Matrix Commercial/Delivery Pods for client-facing agility (L2C, E2C, C2A/L2S).

### Organizational Units & Governance Footprint

| Org Unit | Tier | Autonomy | Units | DoA Mult. | Assigned Roles | R-Steps | DACI Approvals |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Corporate HQ & Enterprise Risk Governance** (`org_corp_hq`) | `corporate_hub` | `high` | 1 | 1.00x | 4 | 2 | 7 |
| **Global Business Services (GBS) Hub** (`org_gbs_shared_services`) | `shared_services_hub` | `medium` | 1 | 0.90x | 9 | 15 | 8 |
| **Federated Operational Spokes (Plants / Hospitals / Branches)** (`org_regional_ops_spokes`) | `regional_spoke` | `high` | 4 | 1.25x | 1 | 2 | 4 |
| **Commercial & Client Delivery Pods (Matrix Edge)** (`org_commercial_matrix_pods`) | `delivery_pod` | `high` | 3 | 1.15x | 1 | 0 | 0 |
| **External Counterparties & Clients** (`org_external_partners`) | `external` | `high` | 1 | 1.00x | 2 | 0 | 0 |

### IT-to-Operating-Model Alignment Diagnostics

- ℹ️ **Shared Enterprise Spine Dependency** (`asset_hcm_platform`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_hcm_platform'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.