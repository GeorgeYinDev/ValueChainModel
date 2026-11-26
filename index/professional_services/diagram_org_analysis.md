# Enterprise Organizational Structure & Operating Model Analysis [Professional Services & Consulting]

> **Active Baseline Archetype**: `hybrid` — **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)**

## 1. Cross-Archetype Operating Model Comparison

| Org Structure Archetype | Cross-Unit Handoffs | Matrix Tension | Centralization (Hub DACI A) | DoA Escalations | Single-Point Hub Exposure | IT-Org Warnings | Structural Overhead (Hrs / Cost) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Top-Down Centralized Hierarchy** (`top_down`) | 14 (60.9%) | 2 (6.7%) | 100.0% | 7 (7 hops) | 100.0% | 0 | +63.0h / +$112 |
| **Matrix Dual-Reporting Organization** (`matrix`) | 11 (40.7%) | 20 (66.7%) | 53.3% | 0 (0 hops) | 67.9% | 1 | +92.0h / +$154 |
| **Hub-and-Spoke Federated Model** (`hub_spoke`) | 7 (30.4%) | 2 (6.7%) | 30.8% | 0 (0 hops) | 33.3% | 1 | +8.0h / +$70 |
| **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)** (`hybrid`) ⭐ | 12 (44.4%) | 14 (46.7%) | 53.3% | 0 (0 hops) | 64.3% | 0 | +35.4h / +$108 |

---

## 2. Active Archetype Detail: Hybrid Operating Model (GBS Core + Federated/Matrix Edge) (`hybrid`)

Modern enterprise hybrid model combining a Centralized Global Business Services (GBS) hub for scale-sensitive back-office spines (S2P, R2R, H2R, RCM), Federated Operational Spokes for site-specific execution (P2M, O2C, P2D), and Matrix Commercial/Delivery Pods for client-facing agility (L2C, E2C, C2A/L2S).

### Organizational Units & Governance Footprint

| Org Unit | Tier | Autonomy | Units | DoA Mult. | Assigned Roles | R-Steps | DACI Approvals |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Corporate HQ & Enterprise Risk Governance** (`org_corp_hq`) | `corporate_hub` | `high` | 1 | 1.00x | 4 | 2 | 8 |
| **Global Business Services (GBS) Hub** (`org_gbs_shared_services`) | `shared_services_hub` | `medium` | 1 | 0.90x | 9 | 16 | 8 |
| **Federated Operational Spokes (Plants / Hospitals / Branches)** (`org_regional_ops_spokes`) | `regional_spoke` | `high` | 4 | 1.25x | 1 | 2 | 4 |
| **Commercial & Client Delivery Pods (Matrix Edge)** (`org_commercial_matrix_pods`) | `delivery_pod` | `high` | 3 | 1.15x | 5 | 8 | 10 |
| **External Counterparties & Clients** (`org_external_partners`) | `external` | `high` | 1 | 1.00x | 3 | 2 | 0 |

### IT-to-Operating-Model Alignment Diagnostics

- ℹ️ **Shared Enterprise Spine Dependency** (`asset_hcm_platform`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_hcm_platform'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.