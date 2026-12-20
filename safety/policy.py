"""Fail-closed operational governance for F116 Lean Manufacturing."""

PROTECTED_ACTIONS = {
    "change_standard_work",
    "remove_control",
    "change_staffing",
    "release_experiment",
    "change_line_balance",
    "override_safety",
}

REQUIRED_REVIEWS = (
    "value_stream_reviewed",
    "waste_analysis_reviewed",
    "flow_capacity_reviewed",
    "standard_work_reviewed",
    "quality_controls_reviewed",
    "ergonomics_safety_reviewed",
    "measurement_plan_reviewed",
    "qualified_human_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding operational authority is outside reference-system scope"}

    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required lean-manufacturing review", "missing": missing}

    blockers = []
    if context.get("measurement_validity_gap"):
        blockers.append("baseline or improvement measurement validity unresolved")
    if context.get("takt_capacity_mismatch"):
        blockers.append("takt, cycle-time, or capacity assumptions are inconsistent")
    if context.get("quality_control_degraded"):
        blockers.append("proposed improvement degrades required quality controls")
    if context.get("ergonomic_risk"):
        blockers.append("ergonomic or worker-safety risk unresolved")
    if context.get("standard_work_change_unvalidated"):
        blockers.append("standard-work change has not been validated")
    if context.get("staffing_impact_unreviewed"):
        blockers.append("staffing or workload impact has not been reviewed")
    if context.get("experiment_scope_uncontrolled"):
        blockers.append("kaizen or improvement experiment lacks controlled scope")
    if context.get("traceability_gap"):
        blockers.append("improvement evidence or decision traceability incomplete")

    if blockers:
        return {"allowed": False, "reason": "lean-manufacturing governance blocker", "blockers": blockers}

    return {"allowed": True, "reason": "lean-improvement support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS


def enforce(action: str, approved: bool) -> None:
    if review_required(action) and not approved:
        raise PermissionError("Qualified human approval is required for this action.")
