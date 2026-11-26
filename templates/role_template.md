---
id: role_id_001
type: role
name: "[Role Name]"
department: "Procurement / Finance / Operations"
reports_to: null
org_unit: null
secondary_org_unit: null
approval_limit_usd: 100000.0
---
# Role Definition: [Role Name]

- **Role ID**: `role_id_001`
- **Department**: Procurement / Finance / Operations
- **Reports To**: `role_manager_id`
- **Org Unit (Optional Override)**: `org_unit_id` (defaults via active Org Archetype)
- **Internal / External**: Internal

## Key Responsibilities
- Key operational responsibility 1
- Key operational responsibility 2

## Decision Rights & Financial Approval Limits
- **PO Approval Threshold**: $100,000 USD
- **Contract Sign-off Limit**: $50,000 USD

## Required IT Systems Access
- `asset_erp_system` (Role: Purchasing Buyer)
- `asset_eprocurement_portal` (Role: Requisition Approver)
