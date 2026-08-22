from orchestration.orchestrator import orchestrate
from safety.policy import authorize


def valid_context():
    return {
        "value_stream_reviewed": True,
        "waste_analysis_reviewed": True,
        "flow_capacity_reviewed": True,
        "standard_work_reviewed": True,
        "quality_controls_reviewed": True,
        "ergonomics_safety_reviewed": True,
        "measurement_plan_reviewed": True,
        "qualified_human_approval": True,
    }


def test_complete_review_can_release_improvement_package():
    result = orchestrate(valid_context())
    assert result["release_allowed"] is True
    assert result["autonomous_standard_work_authority"] is False


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["qualified_human_approval"] = False
    assert orchestrate(context)["release_allowed"] is False


def test_standard_work_change_is_never_autonomous():
    assert authorize("change_standard_work", valid_context())["allowed"] is False


def test_measurement_validity_gap_blocks_release():
    context = valid_context()
    context["measurement_validity_gap"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_takt_capacity_mismatch_blocks_release():
    context = valid_context()
    context["takt_capacity_mismatch"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_quality_control_degradation_blocks_release():
    context = valid_context()
    context["quality_control_degraded"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_ergonomic_risk_blocks_release():
    context = valid_context()
    context["ergonomic_risk"] = True
    assert orchestrate(context)["release_allowed"] is False


def test_uncontrolled_experiment_blocks_release():
    context = valid_context()
    context["experiment_scope_uncontrolled"] = True
    assert orchestrate(context)["release_allowed"] is False
