#!/usr/bin/env python3
"""
Enterprise Organizational Structure & Operating Model Topology Engine
----------------------------------------------------------------------
Models organizational archetypes (Top-Down, Matrix, Hub-and-Spoke, Hybrid)
as an orthogonal, composable dimension over any industry profile.

Provides:
1. Schema-validated loading of org_models/*.json archetypes.
2. Deterministic role-to-org-unit and asset-scope resolution.
3. Structural EA diagnostics:
   - Cross-boundary handoffs (Conway's Law friction)
   - Matrix dual-reporting tension
   - Centralization vs. Autonomy index
   - Delegation of Authority (DoA) escalation hops
   - IT-to-Operating-Model alignment findings
   - Outage blast-radius containment
4. Topology-aware scenario simulation & 4-archetype A/B comparison.
5. Mermaid Org Topology diagram & Markdown EA diagnostic report generation.
"""

from __future__ import annotations

import json
import pathlib
from typing import Any

try:
    import jsonschema
except ImportError:
    jsonschema = None


DEFAULT_ORG_MODEL = "hybrid"
HUB_TIERS = {"corporate_hub", "shared_services_hub"}
SPOKE_TIERS = {"regional_spoke", "delivery_pod"}


def _sanitize_mermaid(text: str) -> str:
    return str(text).replace("&", "&amp;").replace('"', "&quot;")


def list_org_models(org_models_root: pathlib.Path) -> list[dict[str, Any]]:
    models: list[dict[str, Any]] = []
    if not org_models_root.exists():
        return models
    for f in sorted(org_models_root.glob("*.json")):
        try:
            models.append(json.loads(f.read_text(encoding="utf-8")))
        except Exception:
            continue
    return models


def validate_org_model(org_model: dict[str, Any], schema_dir: pathlib.Path | None = None, label: str = "org_model") -> list[str]:
    """Validate an org model against schema/org_structure.schema.json and internal graph invariants."""
    errors: list[str] = []

    if jsonschema and schema_dir:
        schema_file = schema_dir / "org_structure.schema.json"
        if schema_file.exists():
            schema = json.loads(schema_file.read_text(encoding="utf-8"))
            try:
                jsonschema.validate(instance=org_model, schema=schema)
            except jsonschema.exceptions.ValidationError as exc:
                errors.append(f"Schema Validation Error in {label}: {exc.message}")

    units = org_model.get("org_units", [])
    unit_map: dict[str, dict[str, Any]] = {}
    for u in units:
        uid = u.get("id")
        if uid in unit_map:
            errors.append(f"Duplicate org_unit id '{uid}' in {label}")
        elif uid:
            unit_map[uid] = u

    # Check parent_unit / dotted_line_unit references and cycles
    for uid, u in unit_map.items():
        parent = u.get("parent_unit")
        dotted = u.get("dotted_line_unit")
        if parent is not None:
            if parent == uid:
                errors.append(f"Org unit '{uid}' in {label} cannot be its own parent_unit")
            elif parent not in unit_map:
                errors.append(f"Org unit '{uid}' in {label} references unknown parent_unit '{parent}'")
        if dotted is not None:
            if dotted == uid:
                errors.append(f"Org unit '{uid}' in {label} cannot be its own dotted_line_unit")
            elif dotted not in unit_map:
                errors.append(f"Org unit '{uid}' in {label} references unknown dotted_line_unit '{dotted}'")

        # Cycle check on parent_unit
        visited = {uid}
        curr = parent
        while curr and curr in unit_map:
            if curr in visited:
                errors.append(f"Hierarchy cycle detected in {label} involving org_unit '{curr}'")
                break
            visited.add(curr)
            curr = unit_map[curr].get("parent_unit")

    # Check role_unit_mappings references
    mappings = org_model.get("role_unit_mappings", {})
    default_unit = mappings.get("default_unit")
    if default_unit and default_unit not in unit_map:
        errors.append(f"default_unit '{default_unit}' in {label} is not defined in org_units")

    for role_id, m in mappings.get("explicit", {}).items():
        ou = m.get("org_unit")
        su = m.get("secondary_org_unit")
        if ou and ou not in unit_map:
            errors.append(f"Explicit role mapping '{role_id}' in {label} references unknown org_unit '{ou}'")
        if su and su not in unit_map:
            errors.append(f"Explicit role mapping '{role_id}' in {label} references unknown secondary_org_unit '{su}'")

    for idx, rule in enumerate(mappings.get("department_rules", [])):
        ou = rule.get("org_unit")
        su = rule.get("secondary_org_unit")
        if ou and ou not in unit_map:
            errors.append(f"Department rule #{idx} in {label} references unknown org_unit '{ou}'")
        if su and su not in unit_map:
            errors.append(f"Department rule #{idx} in {label} references unknown secondary_org_unit '{su}'")

    for lc_id, gov in org_model.get("lifecycle_governance", {}).items():
        ou = gov.get("owning_unit")
        if ou and ou not in unit_map:
            errors.append(f"Lifecycle governance '{lc_id}' in {label} references unknown owning_unit '{ou}'")

    return errors


def load_org_model(
    org_models_root: pathlib.Path,
    org_model_id: str,
    schema_dir: pathlib.Path | None = None,
) -> dict[str, Any]:
    path = org_models_root / f"{org_model_id}.json"
    if not path.exists():
        raise ValueError(f"Organizational structure model '{org_model_id}' not found at {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    errs = validate_org_model(data, schema_dir=schema_dir, label=f"OrgModel '{org_model_id}'")
    if errs:
        raise ValueError("; ".join(errs))
    return data


def load_all_org_models(
    org_models_root: pathlib.Path,
    schema_dir: pathlib.Path | None = None,
) -> dict[str, dict[str, Any]]:
    models: dict[str, dict[str, Any]] = {}
    if not org_models_root.exists():
        return models
    for f in sorted(org_models_root.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        oid = data.get("org_model_id", f.stem)
        errs = validate_org_model(data, schema_dir=schema_dir, label=f"OrgModel '{oid}'")
        if errs:
            raise ValueError("; ".join(errs))
        models[oid] = data
    return models


def resolve_role_org_unit(
    role_id: str,
    role_data: dict[str, Any],
    org_model: dict[str, Any],
) -> tuple[str, str | None]:
    """Deterministically resolve a role's primary and optional secondary (matrix) org_unit."""
    unit_map = {u["id"]: u for u in org_model.get("org_units", [])}
    mappings = org_model.get("role_unit_mappings", {})

    # 1. Explicit frontmatter on the role file (if valid in this org model)
    fm_unit = role_data.get("org_unit") if isinstance(role_data, dict) else None
    fm_sec = role_data.get("secondary_org_unit") if isinstance(role_data, dict) else None
    if fm_unit and fm_unit in unit_map:
        sec = fm_sec if (fm_sec and fm_sec in unit_map and fm_sec != fm_unit) else unit_map[fm_unit].get("dotted_line_unit")
        return fm_unit, sec

    # 2. Explicit role_id mapping in archetype
    explicit = mappings.get("explicit", {})
    if role_id in explicit:
        ou = explicit[role_id]["org_unit"]
        su = explicit[role_id].get("secondary_org_unit") or unit_map.get(ou, {}).get("dotted_line_unit")
        if su == ou:
            su = None
        return ou, su

    # 3. Department / title / ID keyword matching rules
    haystack = " ".join([
        role_id.replace("_", " "),
        str(role_data.get("name", "")) if isinstance(role_data, dict) else "",
        str(role_data.get("department", "")) if isinstance(role_data, dict) else "",
    ]).lower()

    for rule in mappings.get("department_rules", []):
        if any(kw.lower() in haystack for kw in rule.get("keywords", [])):
            ou = rule["org_unit"]
            su = rule.get("secondary_org_unit") or unit_map.get(ou, {}).get("dotted_line_unit")
            if su == ou:
                su = None
            return ou, su

    # 4. Default unit
    default_unit = mappings.get("default_unit")
    if default_unit and default_unit in unit_map:
        return default_unit, unit_map[default_unit].get("dotted_line_unit")

    first_unit = next(iter(unit_map.keys()))
    return first_unit, unit_map[first_unit].get("dotted_line_unit")


def resolve_asset_scope(
    asset_id: str,
    asset_data: dict[str, Any],
    org_model: dict[str, Any],
) -> str:
    if isinstance(asset_data, dict) and asset_data.get("deployment_scope"):
        return str(asset_data["deployment_scope"])
    expectations = org_model.get("asset_scope_expectations", {})
    if asset_id in expectations:
        return str(expectations[asset_id])
    return "centralized_hub"


def _get_raci(elem: dict[str, Any]) -> dict[str, list[str]]:
    raci = elem.get("raci", {})
    if not isinstance(raci, dict):
        raci = {}
    return {
        "responsible": list(elem.get("responsible") or raci.get("responsible", []) or []),
        "accountable": list(elem.get("accountable") or raci.get("accountable", []) or []),
        "consulted": list(elem.get("consulted") or raci.get("consulted", []) or []),
        "informed": list(elem.get("informed") or raci.get("informed", []) or []),
    }


def _get_daci(elem: dict[str, Any]) -> dict[str, list[str]]:
    daci = elem.get("daci", {})
    raci = _get_raci(elem)
    if not isinstance(daci, dict) or not daci:
        return {
            "driver": raci["responsible"],
            "approver": raci["accountable"],
            "contributor": raci["consulted"],
            "informed": raci["informed"],
        }
    return {
        "driver": list(daci.get("driver", []) or []),
        "approver": list(daci.get("approver", []) or []),
        "contributor": list(daci.get("contributor", []) or []),
        "informed": list(daci.get("informed", []) or []),
    }


def _is_ancestor(unit_a: str, unit_b: str, unit_map: dict[str, dict[str, Any]]) -> bool:
    """Return True if unit_a is an ancestor of unit_b via solid-line parent_unit."""
    curr = unit_map.get(unit_b, {}).get("parent_unit")
    visited = {unit_b}
    while curr and curr not in visited:
        if curr == unit_a:
            return True
        visited.add(curr)
        curr = unit_map.get(curr, {}).get("parent_unit")
    return False


def _hops_to_hub(unit_id: str, unit_map: dict[str, dict[str, Any]]) -> int:
    """Compute solid-line reporting hops from unit_id up to the nearest corporate_hub (or root)."""
    hops = 0
    curr = unit_id
    visited = {curr}
    while curr in unit_map:
        u = unit_map[curr]
        if u.get("tier") == "corporate_hub" or u.get("parent_unit") is None:
            return hops
        parent = u.get("parent_unit")
        if not parent or parent in visited or parent not in unit_map:
            return max(hops, 1)
        hops += 1
        visited.add(parent)
        curr = parent
    return hops


def analyze_org_topology(
    kg_data: dict[str, Any],
    org_model: dict[str, Any],
    lifecycle_id: str = "ALL",
) -> dict[str, Any]:
    """Compute graph-derived EA organizational topology diagnostics for a knowledge graph."""
    elements = kg_data.get("elements", {})
    raw_roles = kg_data.get("roles", {})
    roles: dict[str, dict[str, Any]] = (
        raw_roles if isinstance(raw_roles, dict) else {str(r): {"id": str(r)} for r in raw_roles}
    )
    assets = kg_data.get("assets", {})
    lifecycles = kg_data.get("lifecycles", {})

    unit_map = {u["id"]: dict(u) for u in org_model.get("org_units", [])}
    params = org_model.get("structural_parameters", {})
    handoff_hrs = float(params.get("cross_unit_handoff_hours", 0.0))
    dotted_hrs = float(params.get("dotted_line_coordination_hours", 0.0))
    esc_hrs = float(params.get("escalation_hop_hours", 0.0))
    handoff_cost = float(params.get("coordination_cost_per_handoff_usd", 0.0))

    # 1. Resolve all roles to org units + topology-adjusted effective approval limits
    role_assignments: dict[str, dict[str, Any]] = {}
    unit_roles: dict[str, list[str]] = {uid: [] for uid in unit_map}

    for role_id, rdata in sorted(roles.items()):
        ou, su = resolve_role_org_unit(role_id, rdata, org_model)
        u_obj = unit_map[ou]
        base_limit = float(
            rdata.get("approval_limit_usd")
            or (rdata.get("attributes", {}).get("approval_limit_usd") if isinstance(rdata.get("attributes"), dict) else 0.0)
            or 0.0
        )
        mult = float(u_obj.get("default_approval_limit_multiplier", 1.0))
        eff_limit = round(base_limit * mult, 2)
        role_assignments[role_id] = {
            "role_id": role_id,
            "role_name": rdata.get("name", role_id),
            "org_unit": ou,
            "unit_name": u_obj.get("name", ou),
            "tier": u_obj.get("tier", "functional_dept"),
            "decision_autonomy": u_obj.get("decision_autonomy", "medium"),
            "secondary_org_unit": su,
            "secondary_unit_name": unit_map[su]["name"] if (su and su in unit_map) else None,
            "base_approval_limit_usd": base_limit,
            "effective_approval_limit_usd": eff_limit,
        }
        unit_roles[ou].append(role_id)

    # 2. Filter process steps by lifecycle
    matched_steps: dict[str, dict[str, Any]] = {
        eid: data
        for eid, data in sorted(elements.items())
        if data.get("type") == "process_step"
        and (lifecycle_id == "ALL" or lifecycle_id in data.get("lifecycles", []))
    }

    # Build primary R unit and primary A unit per step
    step_r_unit: dict[str, str | None] = {}
    step_a_unit: dict[str, str | None] = {}
    unit_r_counts: dict[str, int] = {uid: 0 for uid in unit_map}
    unit_a_counts: dict[str, int] = {uid: 0 for uid in unit_map}
    unit_daci_a_counts: dict[str, int] = {uid: 0 for uid in unit_map}

    for eid, data in matched_steps.items():
        raci = _get_raci(data)
        daci = _get_daci(data)

        # Prefer first internal R role if multiple
        r_units = [role_assignments[r]["org_unit"] for r in raci["responsible"] if r in role_assignments]
        internal_r_units = [u for u in r_units if unit_map[u]["tier"] != "external"]
        r_unit = internal_r_units[0] if internal_r_units else (r_units[0] if r_units else None)
        step_r_unit[eid] = r_unit
        if r_unit:
            unit_r_counts[r_unit] += 1

        a_units = [role_assignments[a]["org_unit"] for a in raci["accountable"] if a in role_assignments]
        a_unit = a_units[0] if a_units else None
        step_a_unit[eid] = a_unit
        if a_unit:
            unit_a_counts[a_unit] += 1

        for da in daci["approver"]:
            if da in role_assignments:
                unit_daci_a_counts[role_assignments[da]["org_unit"]] += 1

    # 3. Detect Cross-Boundary Handoffs across process flow edges
    handoff_edges: list[dict[str, Any]] = []
    incoming_handoffs_by_step: dict[str, int] = {eid: 0 for eid in matched_steps}
    total_internal_edges = 0
    cross_unit_handoffs = 0
    external_boundary_handoffs = 0

    for eid, data in matched_steps.items():
        from_unit = step_r_unit.get(eid)
        for rel in data.get("graph_relations", []):
            if not isinstance(rel, dict):
                continue
            rtype = rel.get("relation")
            target = rel.get("target")
            if rtype not in {"feeds_into", "triggers"} or target not in matched_steps or target == eid:
                continue
            to_unit = step_r_unit.get(target)
            if not from_unit or not to_unit:
                continue

            from_tier = unit_map[from_unit]["tier"]
            to_tier = unit_map[to_unit]["tier"]
            is_external = (from_tier == "external") or (to_tier == "external")

            if not is_external:
                total_internal_edges += 1

            if from_unit != to_unit:
                handoff_edges.append({
                    "from_step": eid,
                    "to_step": target,
                    "from_unit": from_unit,
                    "to_unit": to_unit,
                    "from_unit_name": unit_map[from_unit]["name"],
                    "to_unit_name": unit_map[to_unit]["name"],
                    "relation": rtype,
                    "is_external": is_external,
                })
                if is_external:
                    external_boundary_handoffs += 1
                else:
                    cross_unit_handoffs += 1
                    incoming_handoffs_by_step[target] = incoming_handoffs_by_step.get(target, 0) + 1

    # 4. Step-level Matrix Tension, Escalation Hops, Centralization, Blast Radius
    step_diagnostics: dict[str, dict[str, Any]] = {}
    matrix_tension_steps = 0
    delegation_escalations = 0
    total_escalation_hops = 0
    hub_approver_steps = 0
    internal_approver_steps = 0
    single_point_hub_steps = 0
    internal_steps_count = 0

    for eid, data in matched_steps.items():
        raci = _get_raci(data)
        daci = _get_daci(data)
        attrs = data.get("attributes", {}) if isinstance(data.get("attributes"), dict) else {}
        r_unit = step_r_unit.get(eid)
        a_unit = step_a_unit.get(eid)

        r_tier = unit_map[r_unit]["tier"] if r_unit else "functional_dept"
        if r_tier != "external":
            internal_steps_count += 1

        # Centralization check (DACI Approver): centralized if in Hub tier OR a singleton functional HQ dept
        daci_app_unit = None
        for da in daci["approver"]:
            if da in role_assignments:
                daci_app_unit = role_assignments[da]["org_unit"]
                break
        if daci_app_unit and unit_map[daci_app_unit]["tier"] != "external":
            internal_approver_steps += 1
            daci_unit_obj = unit_map[daci_app_unit]
            is_centralized_unit = (
                daci_unit_obj["tier"] in HUB_TIERS
                or (daci_unit_obj["tier"] == "functional_dept" and int(daci_unit_obj.get("unit_count", 1)) == 1)
            )
            if is_centralized_unit:
                hub_approver_steps += 1

        # Single-point Hub exposure check
        r_count = int(unit_map[r_unit].get("unit_count", 1)) if r_unit else 1
        a_count = int(unit_map[a_unit].get("unit_count", 1)) if a_unit else 1
        if r_tier != "external":
            if (r_unit and unit_map[r_unit]["tier"] in HUB_TIERS) or (a_unit and unit_map[a_unit]["tier"] in HUB_TIERS) or (r_count == 1 and a_count == 1):
                single_point_hub_steps += 1

        # Matrix dual-reporting tension check
        tension_reasons: list[str] = []
        for r in raci["responsible"]:
            ra = role_assignments.get(r)
            if ra and ra.get("secondary_org_unit"):
                tension_reasons.append(f"Responsible '{r}' has dotted-line reporting to '{ra['secondary_org_unit']}'")
                break
        for a in raci["accountable"]:
            aa = role_assignments.get(a)
            if aa and aa.get("secondary_org_unit"):
                tension_reasons.append(f"Accountable '{a}' has dotted-line reporting to '{aa['secondary_org_unit']}'")
                break
        if (
            r_unit
            and a_unit
            and r_unit != a_unit
            and unit_map[r_unit]["tier"] != "external"
            and unit_map[a_unit]["tier"] != "external"
            and not _is_ancestor(a_unit, r_unit, unit_map)
            and not _is_ancestor(r_unit, a_unit, unit_map)
        ):
            tension_reasons.append(f"Competing reporting lines between R ('{r_unit}') and A ('{a_unit}')")

        consulted_external_units = {
            role_assignments[c]["org_unit"]
            for c in raci["consulted"]
            if c in role_assignments
            and unit_map[role_assignments[c]["org_unit"]]["tier"] != "external"
            and role_assignments[c]["org_unit"] != r_unit
        }
        if len(consulted_external_units) >= 2:
            tension_reasons.append(f"Consulted stakeholders span {len(consulted_external_units)} external org units")

        has_matrix_tension = len(tension_reasons) > 0
        if has_matrix_tension:
            matrix_tension_steps += 1

        # Delegation of Authority escalation depth:
        # 1) Financial threshold exceeds topology-adjusted effective limit of Accountable role
        # 2) Low-autonomy executing unit must escalate vertically to an ancestor hub/parent for sign-off
        threshold = float(attrs.get("approval_threshold_usd", 0.0) or 0.0)
        eff_approver_limit = 0.0
        escalation_hops = 0
        if raci["accountable"]:
            acc_role = raci["accountable"][0]
            if acc_role in role_assignments:
                eff_approver_limit = role_assignments[acc_role]["effective_approval_limit_usd"]
                if threshold > 0.0 and eff_approver_limit < threshold:
                    escalation_hops = max(1, _hops_to_hub(role_assignments[acc_role]["org_unit"], unit_map))
        if (
            escalation_hops == 0
            and r_unit
            and a_unit
            and r_unit != a_unit
            and unit_map[r_unit].get("decision_autonomy") == "low"
            and _is_ancestor(a_unit, r_unit, unit_map)
        ):
            escalation_hops = max(1, _hops_to_hub(r_unit, unit_map))
        if escalation_hops > 0:
            delegation_escalations += 1
            total_escalation_hops += escalation_hops

        # Step-level blast radius share if this step alone is disrupted locally
        # If either R or A is in a singleton unit (unit_count == 1), disruption hits 100% of enterprise volume.
        if r_tier == "external":
            step_blast_radius = 100.0
        elif r_count > 1 and (a_unit is None or a_count > 1):
            step_blast_radius = round(100.0 / min(r_count, a_count if a_unit else r_count), 1)
        elif r_count > 1:
            # Local execution spoke with Hub oversight: local execution disruption hits 1/r_count
            step_blast_radius = round(100.0 / r_count, 1)
        else:
            step_blast_radius = 100.0

        step_diagnostics[eid] = {
            "step_id": eid,
            "name": data.get("name", eid),
            "lifecycles": data.get("lifecycles", []),
            "r_unit": r_unit,
            "r_unit_name": unit_map[r_unit]["name"] if r_unit else "Unassigned",
            "a_unit": a_unit,
            "a_unit_name": unit_map[a_unit]["name"] if a_unit else "Unassigned",
            "incoming_cross_unit_handoffs": incoming_handoffs_by_step.get(eid, 0),
            "has_matrix_tension": has_matrix_tension,
            "matrix_tension_reasons": tension_reasons,
            "approval_threshold_usd": threshold,
            "effective_approver_limit_usd": eff_approver_limit,
            "escalation_hops": escalation_hops,
            "blast_radius_pct": step_blast_radius,
        }

    # 5. IT-to-Operating-Model Alignment Diagnostics
    it_alignment_findings: list[dict[str, Any]] = []
    asset_consumers: dict[str, set[str]] = {aid: set() for aid in assets}
    for eid, data in matched_steps.items():
        r_unit = step_r_unit.get(eid)
        if not r_unit or unit_map[r_unit]["tier"] == "external":
            continue
        for aid in data.get("asset_dependencies", []):
            if aid in asset_consumers:
                asset_consumers[aid].add(r_unit)

    for aid, adata in sorted(assets.items()):
        consumer_units = asset_consumers.get(aid, set())
        if not consumer_units:
            continue
        scope = resolve_asset_scope(aid, adata, org_model)
        consumer_tiers = {unit_map[u]["tier"] for u in consumer_units}
        has_hub_consumers = bool(consumer_tiers.intersection(HUB_TIERS))
        has_spoke_consumers = bool(consumer_tiers.intersection(SPOKE_TIERS))

        if scope == "centralized_hub" and has_spoke_consumers and not has_hub_consumers:
            it_alignment_findings.append({
                "severity": "warning",
                "asset_id": aid,
                "asset_name": adata.get("name", aid),
                "asset_scope": scope,
                "issue_type": "Centralized Rigidity Bottleneck",
                "detail": (
                    f"Federated/pod units ({', '.join(sorted(consumer_units))}) depend exclusively on centralized hub system '{aid}'. "
                    "A single hub outage or rigid global change freeze halts local spoke autonomy."
                ),
            })
        elif scope == "federated_spoke" and has_hub_consumers:
            it_alignment_findings.append({
                "severity": "warning",
                "asset_id": aid,
                "asset_name": adata.get("name", aid),
                "asset_scope": scope,
                "issue_type": "Data Fragmentation & Consolidation Risk",
                "detail": (
                    f"Corporate/GBS Hub units ({', '.join(sorted(u for u in consumer_units if unit_map[u]['tier'] in HUB_TIERS))}) "
                    f"rely on federated spoke-level system '{aid}', increasing intercompany reconciliation and audit drift."
                ),
            })
        elif scope == "centralized_hub" and has_hub_consumers and has_spoke_consumers:
            it_alignment_findings.append({
                "severity": "info",
                "asset_id": aid,
                "asset_name": adata.get("name", aid),
                "asset_scope": scope,
                "issue_type": "Shared Enterprise Spine Dependency",
                "detail": (
                    f"Both Hub and Spoke/Pod units share centralized system '{aid}'. "
                    "Provides unified data standards, but creates a 100% single-point blast radius during platform outages."
                ),
            })

    # 6. Aggregate KPIs
    total_steps = len(matched_steps)
    cross_unit_handoff_ratio = round((cross_unit_handoffs / total_internal_edges * 100.0), 1) if total_internal_edges > 0 else 0.0
    matrix_tension_pct = round((matrix_tension_steps / total_steps * 100.0), 1) if total_steps > 0 else 0.0
    centralization_index_pct = round((hub_approver_steps / internal_approver_steps * 100.0), 1) if internal_approver_steps > 0 else 0.0
    single_point_hub_exposure_pct = round((single_point_hub_steps / internal_steps_count * 100.0), 1) if internal_steps_count > 0 else 0.0

    structural_time_overhead_hours = round(
        (cross_unit_handoffs * handoff_hrs)
        + (matrix_tension_steps * dotted_hrs)
        + (total_escalation_hops * esc_hrs),
        1,
    )
    structural_cost_overhead_usd = round(cross_unit_handoffs * handoff_cost, 2)

    enriched_units = []
    for u in org_model.get("org_units", []):
        uid = u["id"]
        enriched = dict(u)
        enriched["assigned_roles"] = sorted(unit_roles.get(uid, []))
        enriched["r_step_count"] = unit_r_counts.get(uid, 0)
        enriched["a_step_count"] = unit_a_counts.get(uid, 0)
        enriched["daci_approver_count"] = unit_daci_a_counts.get(uid, 0)
        enriched_units.append(enriched)

    active_lc_gov = {
        lc_id: gov
        for lc_id, gov in org_model.get("lifecycle_governance", {}).items()
        if lc_id in lifecycles or lifecycle_id == lc_id
    }

    return {
        "org_model_id": org_model["org_model_id"],
        "name": org_model["name"],
        "archetype_type": org_model["archetype_type"],
        "description": org_model.get("description", ""),
        "lifecycle_scope": lifecycle_id,
        "structural_parameters": params,
        "org_units": enriched_units,
        "role_assignments": role_assignments,
        "lifecycle_governance": active_lc_gov,
        "metrics": {
            "total_steps": total_steps,
            "total_internal_edges": total_internal_edges,
            "cross_unit_handoffs": cross_unit_handoffs,
            "external_boundary_handoffs": external_boundary_handoffs,
            "cross_unit_handoff_ratio": cross_unit_handoff_ratio,
            "matrix_tension_steps": matrix_tension_steps,
            "matrix_tension_pct": matrix_tension_pct,
            "centralization_index_pct": centralization_index_pct,
            "delegation_escalations": delegation_escalations,
            "total_escalation_hops": total_escalation_hops,
            "single_point_hub_exposure_pct": single_point_hub_exposure_pct,
            "it_alignment_warnings": sum(1 for f in it_alignment_findings if f["severity"] == "warning"),
            "it_alignment_findings_count": len(it_alignment_findings),
            "structural_time_overhead_hours": structural_time_overhead_hours,
            "structural_cost_overhead_usd": structural_cost_overhead_usd,
        },
        "step_diagnostics": step_diagnostics,
        "handoff_edges": handoff_edges,
        "it_alignment_findings": it_alignment_findings,
    }


def compute_org_adjusted_simulation(
    kg_data: dict[str, Any],
    scenario: dict[str, Any],
    org_model: dict[str, Any],
) -> dict[str, Any]:
    """Run topology-aware scenario simulation combining pure process math with org-structure friction & blast radius."""
    elements = kg_data.get("elements", {})
    assets = kg_data.get("assets", {})
    lifecycles = kg_data.get("lifecycles", {})
    target_lifecycle = scenario.get("target_lifecycle", "ALL")

    analysis = analyze_org_topology(kg_data, org_model, lifecycle_id=target_lifecycle)
    step_diags = analysis["step_diagnostics"]
    params = org_model.get("structural_parameters", {})

    handoff_hrs = float(params.get("cross_unit_handoff_hours", 0.0))
    dotted_hrs = float(params.get("dotted_line_coordination_hours", 0.0))
    esc_hrs = float(params.get("escalation_hop_hours", 0.0))
    handoff_cost = float(params.get("coordination_cost_per_handoff_usd", 0.0))
    rep_cost_factor = float(params.get("replicated_unit_cost_factor", 1.0))

    shocks = scenario.get("shocks", [])
    shock_map: dict[str, list[dict[str, Any]]] = {}
    for s in shocks:
        tid = s.get("target_element_id")
        if tid:
            shock_map.setdefault(tid, []).append(s)

    lf_manifest = lifecycles.get(target_lifecycle, {})
    order_map = {m.get("step_id"): m.get("order", 999) for m in lf_manifest.get("milestones", [])}
    sorted_elem_ids = sorted(elements.keys(), key=lambda eid: (order_map.get(eid, 999), eid))

    pure_base_time = 0.0
    pure_shock_time = 0.0
    pure_base_cost = 0.0
    pure_shock_cost = 0.0

    org_base_time = 0.0
    org_shock_time = 0.0
    org_base_cost = 0.0
    org_shock_cost = 0.0

    rows: list[dict[str, Any]] = []
    shocked_step_blast_radii: list[float] = []
    hub_asset_shocked = False

    # Check if any shocked target is a centralized hub asset directly
    for tid in shock_map:
        if tid in assets:
            if resolve_asset_scope(tid, assets[tid], org_model) == "centralized_hub":
                hub_asset_shocked = True

    for eid in sorted_elem_ids:
        elem = elements[eid]
        if target_lifecycle not in elem.get("lifecycles", []):
            continue
        if elem.get("type") != "process_step":
            continue

        attrs = elem.get("attributes", {}) if isinstance(elem.get("attributes"), dict) else {}
        base_time = float(attrs.get("baseline_cycle_time_hours", elem.get("baseline_cycle_time_hours", 0.0)))
        base_cost = float(attrs.get("baseline_cost_per_unit", elem.get("baseline_cost_per_unit", 0.0)))
        base_auto = float(attrs.get("automation_rate", elem.get("automation_rate", 1.0)))
        base_err = float(attrs.get("error_rate", elem.get("error_rate", 0.0)))

        s_time, s_cost, s_auto, s_err = base_time, base_cost, base_auto, base_err
        is_shocked = eid in shock_map

        if is_shocked:
            for s_spec in shock_map[eid]:
                mod = s_spec.get("attribute_modifier")
                mult = float(s_spec.get("multiplier", 1.0))
                delta = float(s_spec.get("additive_delta", 0.0))
                if mod == "baseline_cycle_time_hours":
                    s_time = (s_time * mult) + delta
                elif mod == "baseline_cost_per_unit":
                    s_cost = (s_cost * mult) + delta
                elif mod == "automation_rate":
                    s_auto = max(0.0, min(1.0, (s_auto * mult) + delta))
                elif mod == "error_rate":
                    s_err = max(0.0, min(1.0, (s_err * mult) + delta))

        eff_base_time = base_time * (1.0 + base_err)
        eff_base_cost = base_cost * (1.0 + base_err)
        eff_s_time = s_time * (1.0 + s_err)
        eff_s_cost = s_cost * (1.0 + s_err)

        pure_base_time += eff_base_time
        pure_shock_time += eff_s_time
        pure_base_cost += eff_base_cost
        pure_shock_cost += eff_s_cost

        # Structural overhead derived from graph topology
        diag = step_diags.get(eid, {})
        handoffs = int(diag.get("incoming_cross_unit_handoffs", 0))
        has_tension = bool(diag.get("has_matrix_tension", False))
        esc_hops = int(diag.get("escalation_hops", 0))

        base_struct_time = (handoffs * handoff_hrs) + ((1 if has_tension else 0) * dotted_hrs) + (esc_hops * esc_hrs)
        # Under stress, error/rework amplifies coordination & escalation overhead proportionally
        shock_stress_mult = (1.0 + s_err) / (1.0 + base_err) if is_shocked else 1.0
        shock_struct_time = base_struct_time * shock_stress_mult

        step_org_base_time = eff_base_time + base_struct_time
        step_org_shock_time = eff_s_time + shock_struct_time

        step_org_base_cost = (eff_base_cost * rep_cost_factor) + (handoffs * handoff_cost)
        step_org_shock_cost = (eff_s_cost * rep_cost_factor) + (handoffs * handoff_cost * shock_stress_mult)

        org_base_time += step_org_base_time
        org_shock_time += step_org_shock_time
        org_base_cost += step_org_base_cost
        org_shock_cost += step_org_shock_cost

        if is_shocked:
            # Check if step relies on a centralized hub asset when disrupted
            step_blast = float(diag.get("blast_radius_pct", 100.0))
            if any(
                resolve_asset_scope(aid, assets.get(aid, {}), org_model) == "centralized_hub"
                for aid in elem.get("asset_dependencies", [])
            ) and ("outage" in scenario.get("scenario_id", "").lower() or "freeze" in scenario.get("scenario_id", "").lower()):
                step_blast = 100.0
            shocked_step_blast_radii.append(step_blast)

        time_delta_pct = ((step_org_shock_time - step_org_base_time) / step_org_base_time * 100.0) if step_org_base_time > 0 else 0.0
        cost_delta_pct = ((step_org_shock_cost - step_org_base_cost) / step_org_base_cost * 100.0) if step_org_base_cost > 0 else 0.0

        rows.append({
            "id": eid,
            "name": elem.get("name", eid),
            "r_unit": diag.get("r_unit_name", "Unassigned"),
            "pure_base_time": eff_base_time,
            "pure_shock_time": eff_s_time,
            "org_base_time": step_org_base_time,
            "org_shock_time": step_org_shock_time,
            "structural_overhead_hours": round(shock_struct_time, 1),
            "time_delta_pct": time_delta_pct,
            "org_base_cost": step_org_base_cost,
            "org_shock_cost": step_org_shock_cost,
            "cost_delta_pct": cost_delta_pct,
            "escalation_hops": esc_hops,
            "has_matrix_tension": has_tension,
        })

    if hub_asset_shocked:
        blast_radius_pct = 100.0
    elif shocked_step_blast_radii:
        blast_radius_pct = max(shocked_step_blast_radii)
    else:
        blast_radius_pct = analysis["metrics"]["single_point_hub_exposure_pct"]

    org_time_delta_pct = ((org_shock_time - org_base_time) / org_base_time * 100.0) if org_base_time > 0 else 0.0
    org_cost_delta_pct = ((org_shock_cost - org_base_cost) / org_base_cost * 100.0) if org_base_cost > 0 else 0.0

    # Weighted enterprise impact accounts for blast-radius containment in federated spokes
    enterprise_weighted_time_delta_pct = round(org_time_delta_pct * (blast_radius_pct / 100.0), 1)

    return {
        "org_model_id": org_model["org_model_id"],
        "org_model_name": org_model["name"],
        "archetype_type": org_model["archetype_type"],
        "target_lifecycle": target_lifecycle,
        "pure_baseline_time": round(pure_base_time, 2),
        "pure_shocked_time": round(pure_shock_time, 2),
        "pure_baseline_cost": round(pure_base_cost, 2),
        "pure_shocked_cost": round(pure_shock_cost, 2),
        "org_baseline_time": round(org_base_time, 2),
        "org_shocked_time": round(org_shock_time, 2),
        "org_time_delta_pct": round(org_time_delta_pct, 1),
        "org_baseline_cost": round(org_base_cost, 2),
        "org_shocked_cost": round(org_shock_cost, 2),
        "org_cost_delta_pct": round(org_cost_delta_pct, 1),
        "blast_radius_pct": round(blast_radius_pct, 1),
        "enterprise_weighted_time_delta_pct": enterprise_weighted_time_delta_pct,
        "metrics": analysis["metrics"],
        "rows": rows,
    }


def generate_mermaid_org_topology(org_analysis: dict[str, Any], org_model: dict[str, Any]) -> str:
    """Generate a Mermaid flowchart showing Organizational Units, solid/dotted reporting lines, and handoff traffic."""
    lines = [
        "flowchart TD",
        "  classDef corpHub fill:#312e81,stroke:#818cf8,stroke-width:2px,color:#eef2ff,rx:10,ry:10;",
        "  classDef gbsHub fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ecfdf5,rx:8,ry:8;",
        "  classDef funcDept fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#f0f9ff,rx:8,ry:8;",
        "  classDef spoke fill:#451a03,stroke:#fbbf24,stroke-width:2px,color:#fef3c7,rx:8,ry:8;",
        "  classDef pod fill:#3b0764,stroke:#c084fc,stroke-width:2px,color:#faf5ff,rx:8,ry:8;",
        "  classDef extUnit fill:#1f2937,stroke:#94a3b8,stroke-width:2px,stroke-dasharray: 4 4,color:#e2e8f0,rx:6,ry:6;",
        "",
    ]

    tier_class = {
        "corporate_hub": "corpHub",
        "shared_services_hub": "gbsHub",
        "functional_dept": "funcDept",
        "regional_spoke": "spoke",
        "delivery_pod": "pod",
        "external": "extUnit",
    }

    units = org_analysis.get("org_units", [])
    for u in units:
        uid = u["id"]
        name = _sanitize_mermaid(u["name"])
        tier = u.get("tier", "functional_dept")
        autonomy = u.get("decision_autonomy", "medium").upper()
        count = int(u.get("unit_count", 1))
        count_badge = f" ×{count} units" if count > 1 else ""
        r_cnt = u.get("r_step_count", 0)
        a_cnt = u.get("daci_approver_count", 0)
        role_cnt = len(u.get("assigned_roles", []))
        cls = tier_class.get(tier, "funcDept")
        lines.append(
            f'  {uid}["<b>{name}</b><br/><small>{tier}{count_badge} | Autonomy: {autonomy}</small>'
            f'<br/>Roles: {role_cnt} | R-Steps: {r_cnt} | DACI Approvals: {a_cnt}"]:::{cls}'
        )

    lines.append("\n  %% Reporting Lines (Solid = Direct, Dashed = Matrix Dotted-Line)")
    for u in units:
        uid = u["id"]
        parent = u.get("parent_unit")
        dotted = u.get("dotted_line_unit")
        if parent:
            lines.append(f"  {parent} --> {uid}")
        if dotted:
            lines.append(f"  {dotted} -. Matrix Dotted-Line .-> {uid}")

    # Aggregate cross-unit handoff counts
    handoff_counts: dict[tuple[str, str], int] = {}
    for edge in org_analysis.get("handoff_edges", []):
        if edge.get("is_external"):
            continue
        pair = (edge["from_unit"], edge["to_unit"])
        handoff_counts[pair] = handoff_counts.get(pair, 0) + 1

    if handoff_counts:
        lines.append("\n  %% Operational Process Handoffs Across Units")
        for (fu, tu), cnt in sorted(handoff_counts.items()):
            lines.append(f"  {fu} == {cnt} handoff(s) ==> {tu}")

    return "\n".join(lines)


def generate_org_analysis_markdown(
    kg_data: dict[str, Any],
    all_analyses: dict[str, dict[str, Any]],
    active_org_model_id: str,
) -> str:
    """Generate a comprehensive Markdown EA Organizational Topology Comparison & Diagnostic Report."""
    prof_name = kg_data.get("profile", {}).get("name", "Enterprise")
    active = all_analyses.get(active_org_model_id) or next(iter(all_analyses.values()))

    md: list[str] = [
        f"# Enterprise Organizational Structure & Operating Model Analysis [{prof_name}]\n",
        f"> **Active Baseline Archetype**: `{active['org_model_id']}` — **{active['name']}**\n",
        "## 1. Cross-Archetype Operating Model Comparison\n",
        "| Org Structure Archetype | Cross-Unit Handoffs | Matrix Tension | Centralization (Hub DACI A) | DoA Escalations | Single-Point Hub Exposure | IT-Org Warnings | Structural Overhead (Hrs / Cost) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for oid in ["top_down", "matrix", "hub_spoke", "hybrid"]:
        if oid not in all_analyses:
            continue
        a = all_analyses[oid]
        m = a["metrics"]
        marker = " ⭐" if oid == active["org_model_id"] else ""
        md.append(
            f"| **{a['name']}** (`{oid}`){marker} | "
            f"{m['cross_unit_handoffs']} ({m['cross_unit_handoff_ratio']}%) | "
            f"{m['matrix_tension_steps']} ({m['matrix_tension_pct']}%) | "
            f"{m['centralization_index_pct']}% | "
            f"{m['delegation_escalations']} ({m['total_escalation_hops']} hops) | "
            f"{m['single_point_hub_exposure_pct']}% | "
            f"{m['it_alignment_warnings']} | "
            f"+{m['structural_time_overhead_hours']}h / +${m['structural_cost_overhead_usd']:.0f} |"
        )

    md.append(f"\n---\n\n## 2. Active Archetype Detail: {active['name']} (`{active['org_model_id']}`)\n")
    md.append(f"{active.get('description', '')}\n")
    md.append("### Organizational Units & Governance Footprint\n")
    md.append("| Org Unit | Tier | Autonomy | Units | DoA Mult. | Assigned Roles | R-Steps | DACI Approvals |")
    md.append("| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |")

    for u in active.get("org_units", []):
        md.append(
            f"| **{u['name']}** (`{u['id']}`) | `{u['tier']}` | `{u['decision_autonomy']}` | "
            f"{u.get('unit_count', 1)} | {u.get('default_approval_limit_multiplier', 1.0):.2f}x | "
            f"{len(u.get('assigned_roles', []))} | {u.get('r_step_count', 0)} | {u.get('daci_approver_count', 0)} |"
        )

    md.append("\n### IT-to-Operating-Model Alignment Diagnostics\n")
    findings = active.get("it_alignment_findings", [])
    if not findings:
        md.append("✅ No IT-to-Operating-Model structural misalignments detected.\n")
    else:
        for f in findings:
            icon = "⚠️" if f["severity"] == "warning" else "ℹ️"
            md.append(f"- {icon} **{f['issue_type']}** (`{f['asset_id']}`, scope: `{f['asset_scope']}`): {f['detail']}")

    return "\n".join(md)
