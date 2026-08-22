from orchestration.orchestrator import orchestrate

REFERENCE_CONTEXT = {
    "value_stream_reviewed": True,
    "waste_analysis_reviewed": True,
    "flow_capacity_reviewed": True,
    "standard_work_reviewed": True,
    "quality_controls_reviewed": True,
    "ergonomics_safety_reviewed": True,
    "measurement_plan_reviewed": True,
    "qualified_human_approval": True,
}

if __name__ == "__main__":
    print(orchestrate(REFERENCE_CONTEXT))
