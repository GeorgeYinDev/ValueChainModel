import json
import pathlib
import subprocess
import sys

ROOT_DIR = pathlib.Path(__file__).parent.parent.resolve()
sys.path.insert(0, str(ROOT_DIR))

from tools.vcm_org import load_all_org_models, validate_org_model  # noqa: E402

ORG_MODELS_DIR = ROOT_DIR / "org_models"
SCHEMA_DIR = ROOT_DIR / "schema"
VALIDATOR_SCRIPT = ROOT_DIR / "tools" / "validate_and_build.py"
SIMULATOR_SCRIPT = ROOT_DIR / "tools" / "simulate_scenario.py"


def test_all_builtin_org_models_valid():
    """All four canonical organizational archetypes pass JSON schema and graph invariants."""
    models = load_all_org_models(ORG_MODELS_DIR, schema_dir=SCHEMA_DIR)
    assert set(models.keys()) == {"top_down", "matrix", "hub_spoke", "hybrid"}
    for oid, om in models.items():
        errs = validate_org_model(om, schema_dir=SCHEMA_DIR, label=oid)
        assert errs == [], f"Unexpected errors in {oid}: {errs}"


def test_org_model_rejects_hierarchy_cycle_and_dangling_ref():
    """Validator catches parent_unit cycles and undefined org_unit references."""
    bad_model = {
        "org_model_id": "bad_cycle",
        "name": "Bad Cycle",
        "archetype_type": "top_down",
        "version": "1.0.0",
        "description": "Invalid model for negative test.",
        "org_units": [
            {
                "id": "unit_a",
                "name": "Unit A",
                "tier": "corporate_hub",
                "decision_autonomy": "high",
                "parent_unit": "unit_b",
            },
            {
                "id": "unit_b",
                "name": "Unit B",
                "tier": "functional_dept",
                "decision_autonomy": "low",
                "parent_unit": "unit_a",
            },
        ],
        "role_unit_mappings": {
            "default_unit": "unit_missing",
        },
        "structural_parameters": {
            "cross_unit_handoff_hours": 1.0,
            "dotted_line_coordination_hours": 0.0,
            "escalation_hop_hours": 2.0,
            "coordination_cost_per_handoff_usd": 5.0,
            "replicated_unit_cost_factor": 1.0,
        },
    }
    errs = validate_org_model(bad_model, schema_dir=SCHEMA_DIR, label="bad_cycle")
    assert any("cycle" in e.lower() for e in errs), f"Expected cycle error, got: {errs}"
    assert any("unit_missing" in e for e in errs), f"Expected missing default_unit error, got: {errs}"


def test_archetype_structural_differentiation(tmp_path):
    """Verify Top-Down, Matrix, Hub-and-Spoke, and Hybrid yield meaningfully distinct EA diagnostics."""
    out_base = tmp_path / "index"
    res = subprocess.run(
        [
            "uv", "run", str(VALIDATOR_SCRIPT),
            "--profile", "manufacturing",
            "--org-model", "hybrid",
            "--output-dir", str(out_base),
        ],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, f"Validator failed: {res.stderr}\n{res.stdout}"

    kg = json.loads((out_base / "manufacturing" / "knowledge_graph.json").read_text(encoding="utf-8"))
    analyses = kg["org_analyses"]
    assert set(analyses.keys()) == {"top_down", "matrix", "hub_spoke", "hybrid"}

    td = analyses["top_down"]["metrics"]
    mx = analyses["matrix"]["metrics"]
    hs = analyses["hub_spoke"]["metrics"]
    hy = analyses["hybrid"]["metrics"]

    # Top-Down must have strictly higher Centralization, Single-Point Hub exposure, and vertical escalations than Hub-and-Spoke
    assert td["centralization_index_pct"] > hs["centralization_index_pct"]
    assert td["single_point_hub_exposure_pct"] > hs["single_point_hub_exposure_pct"]
    assert td["delegation_escalations"] > hs["delegation_escalations"]
    # Matrix must have strictly higher dual-reporting tension than Top-Down
    assert mx["matrix_tension_steps"] > td["matrix_tension_steps"]
    # Hybrid must sit strictly between Top-Down and Hub-and-Spoke in centralization
    assert hs["centralization_index_pct"] < hy["centralization_index_pct"] < td["centralization_index_pct"]
    assert (out_base / "manufacturing" / "diagram_org_topology.mmd").exists()
    assert (out_base / "manufacturing" / "diagram_org_analysis.md").exists()

    html = (out_base / "manufacturing" / "value_chain_visualizer.html").read_text(encoding="utf-8")
    assert "tab-org" in html
    assert "orgAnalyses" in html


def test_simulation_org_model_and_comparison():
    """Verify --org-model and --compare-org-models run cleanly and differentiate blast radius."""
    res_single = subprocess.run(
        [
            "uv", "run", str(SIMULATOR_SCRIPT),
            "--profile", "manufacturing",
            "--org-model", "hub_spoke",
            "scenario_credit_hold_surge",
        ],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
    )
    assert res_single.returncode == 0, f"Simulator failed: {res_single.stderr}\n{res_single.stdout}"
    assert "Org-Topology Adjusted Summary [hub_spoke]" in res_single.stdout
    assert "Blast Radius Exposure" in res_single.stdout

    res_compare = subprocess.run(
        [
            "uv", "run", str(SIMULATOR_SCRIPT),
            "--profile", "manufacturing",
            "--compare-org-models",
            "scenario_credit_hold_surge",
        ],
        cwd=ROOT_DIR,
        capture_output=True,
        text=True,
    )
    assert res_compare.returncode == 0, f"Comparison failed: {res_compare.stderr}\n{res_compare.stdout}"
    for oid in ["top_down", "matrix", "hub_spoke", "hybrid"]:
        assert f"[{oid}" in res_compare.stdout
    assert "Org Comparison Report written to:" in res_compare.stdout
