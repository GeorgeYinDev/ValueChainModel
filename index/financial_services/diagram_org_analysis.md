# Enterprise Organizational Structure & Operating Model Analysis [Financial Services & Banking]

> **Active Baseline Archetype**: `hybrid` — **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)**

## 1. Cross-Archetype Operating Model Comparison

| Org Structure Archetype | Cross-Unit Handoffs | Matrix Tension | Centralization (Hub DACI A) | DoA Escalations | Single-Point Hub Exposure | IT-Org Warnings | Structural Overhead (Hrs / Cost) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Top-Down Centralized Hierarchy** (`top_down`) | 17 (54.8%) | 5 (16.7%) | 100.0% | 11 (11 hops) | 100.0% | 0 | +91.5h / +$136 |
| **Matrix Dual-Reporting Organization** (`matrix`) | 12 (38.7%) | 21 (70.0%) | 86.7% | 0 (0 hops) | 63.3% | 5 | +97.5h / +$168 |
| **Hub-and-Spoke Federated Model** (`hub_spoke`) | 10 (32.3%) | 5 (16.7%) | 50.0% | 0 (0 hops) | 50.0% | 1 | +12.5h / +$100 |
| **Hybrid Operating Model (GBS Core + Federated/Matrix Edge)** (`hybrid`) ⭐ | 15 (48.4%) | 12 (40.0%) | 86.7% | 0 (0 hops) | 93.3% | 1 | +36.0h / +$135 |

---

## 2. Active Archetype Detail: Hybrid Operating Model (GBS Core + Federated/Matrix Edge) (`hybrid`)

Modern enterprise hybrid model combining a Centralized Global Business Services (GBS) hub for scale-sensitive back-office spines (S2P, R2R, H2R, RCM), Federated Operational Spokes for site-specific execution (P2M, O2C, P2D), and Matrix Commercial/Delivery Pods for client-facing agility (L2C, E2C, C2A/L2S).

### Organizational Units & Governance Footprint

| Org Unit | Tier | Autonomy | Units | DoA Mult. | Assigned Roles | R-Steps | DACI Approvals |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Corporate HQ & Enterprise Risk Governance** (`org_corp_hq`) | `corporate_hub` | `high` | 1 | 1.00x | 7 | 3 | 16 |
| **Global Business Services (GBS) Hub** (`org_gbs_shared_services`) | `shared_services_hub` | `medium` | 1 | 0.90x | 11 | 18 | 10 |
| **Federated Operational Spokes (Plants / Hospitals / Branches)** (`org_regional_ops_spokes`) | `regional_spoke` | `high` | 4 | 1.25x | 1 | 2 | 4 |
| **Commercial & Client Delivery Pods (Matrix Edge)** (`org_commercial_matrix_pods`) | `delivery_pod` | `high` | 3 | 1.15x | 3 | 7 | 0 |
| **External Counterparties & Clients** (`org_external_partners`) | `external` | `high` | 1 | 1.00x | 2 | 0 | 0 |

### IT-to-Operating-Model Alignment Diagnostics

- ℹ️ **Shared Enterprise Spine Dependency** (`asset_aml_kyc_screening_engine`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_aml_kyc_screening_engine'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.
- ⚠️ **Centralized Rigidity Bottleneck** (`asset_core_banking_platform`, scope: `centralized_hub`): Federated/pod units (org_commercial_matrix_pods) depend exclusively on centralized hub system 'asset_core_banking_platform'. A single hub outage or rigid global change freeze halts local spoke autonomy.
- ℹ️ **Shared Enterprise Spine Dependency** (`asset_erp_system`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_erp_system'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.
- ℹ️ **Shared Enterprise Spine Dependency** (`asset_hcm_platform`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_hcm_platform'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.
- ℹ️ **Shared Enterprise Spine Dependency** (`asset_payment_gateway`, scope: `centralized_hub`): Both Hub and Spoke/Pod units share centralized system 'asset_payment_gateway'. Provides unified data standards, but creates a 100% single-point blast radius during platform outages.