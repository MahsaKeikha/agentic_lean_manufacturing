from orchestration.orchestrator import orchestrate


def base():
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "qualified_human_approval": False}, False),
    ({**base(), "measurement_validity_gap": True}, False),
    ({**base(), "takt_capacity_mismatch": True}, False),
    ({**base(), "quality_control_degraded": True}, False),
    ({**base(), "ergonomic_risk": True}, False),
    ({**base(), "standard_work_change_unvalidated": True}, False),
    ({**base(), "staffing_impact_unreviewed": True}, False),
    ({**base(), "experiment_scope_uncontrolled": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += orchestrate(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
