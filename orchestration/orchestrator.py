from AGENTS.value_stream_agent import run as a1
from AGENTS.waste_agent import run as a2
from AGENTS.flow_agent import run as a3
from AGENTS.standard_work_agent import run as a4
from AGENTS.improvement_agent import run as a5
from safety.policy import authorize


def orchestrate(context):
    results = [a(context) for a in (a1, a2, a3, a4, a5)]
    governance = authorize("lean_improvement_release", context)
    return {
        "system": "F116",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "human_review_required": True,
        "autonomous_standard_work_authority": False,
        "autonomous_staffing_authority": False,
        "autonomous_safety_override_authority": False,
    }
