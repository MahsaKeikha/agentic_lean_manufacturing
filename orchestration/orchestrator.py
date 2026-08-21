from AGENTS.value_stream_agent import run as a1
from AGENTS.waste_agent import run as a2
from AGENTS.flow_agent import run as a3
from AGENTS.standard_work_agent import run as a4
from AGENTS.improvement_agent import run as a5
def orchestrate(c): return [a(c) for a in (a1,a2,a3,a4,a5)]