# F116 | Agentic Lean Manufacturing | L3 Gold Standard | v1.0

A governed five-agent reference architecture for lean manufacturing analysis across value-stream mapping, waste identification, flow and capacity analysis, standard-work review, controlled improvement planning, measurement discipline, ergonomics, quality, safety, evidence traceability, and qualified human approval.

F116 is improvement-support only. It can structure lean evidence, identify improvement opportunities, compare alternatives, design bounded experiments, and prepare review packages, but it cannot autonomously change standard work, staffing, controls, line balance, safety requirements, or production procedures.

## Lean improvement lifecycle

```text
Current-State Context
    -> Value-Stream Mapping
    -> Waste Analysis
    -> Flow and Capacity Review
    -> Standard-Work Review
    -> Improvement Hypothesis
    -> Controlled Experiment Plan
    -> Measurement and Safety Review
    -> Qualified Human Approval
```

The workflow fails closed when baseline validity, flow assumptions, quality safeguards, ergonomic or safety risks, staffing impacts, change validation, experiment scope, or evidence traceability remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Value Stream Agent | Maps current-state process flow, information flow, cycle times, queues, inventory, and dependencies | What is actually happening across the end-to-end process? |
| Waste Agent | Identifies forms of waste and distinguishes symptoms from root causes | Where is non-value-added activity occurring, and why? |
| Flow Agent | Reviews takt, cycle time, capacity, WIP, bottlenecks, line balance, and pull-flow constraints | Is the proposed flow physically and operationally feasible? |
| Standard Work Agent | Reviews current and proposed standard work, quality controls, sequence, workload, and operator requirements | Can the work be performed consistently, safely, and as specified? |
| Improvement Agent | Structures improvement hypotheses, bounded experiments, metrics, risks, rollback criteria, and governance checks | What improvement can be tested without bypassing quality, safety, or workforce authority? |

The agents provide structured support. They do not replace operators, manufacturing engineers, industrial engineers, quality personnel, ergonomists, safety professionals, supervisors, labor representatives, or authorized operations leaders.

## Repository structure

```text
AGENTS/
├── value_stream_agent.py
├── waste_agent.py
├── flow_agent.py
├── standard_work_agent.py
└── improvement_agent.py

SKILLS/
├── value_stream_reasoning.py
├── waste_reasoning.py
├── flow_reasoning.py
├── standard_work_review.py
└── experiment_reasoning.py

TOOLS/
├── value_stream_map.py
├── waste_register.py
├── flow_table.py
├── experiment_log.py
└── review_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

The architecture separates lean reasoning from deterministic maps, tables, registers, experiment logs, review gates, evaluation, and observability.

## Current-state definition

Lean analysis begins with a defensible current state rather than an assumed problem statement.

A current-state record can include:

```text
product_or_family
customer_demand
process_steps
cycle_times
changeover_times
uptime
queues
WIP
inventory
scrap
rework
inspection points
staffing
shift pattern
material flow
information flow
quality controls
safety controls
constraints
```

F116 should preserve where each input came from and should identify missing or stale evidence instead of inventing a complete map.

## Value-stream mapping

`SKILLS/value_stream_reasoning.py` and `TOOLS/value_stream_map.py` support structured current-state and future-state mapping.

A value-stream map can represent:

- process sequence
- material movement
- information flow
- customer demand
- supplier replenishment
- cycle time
- changeover time
- uptime
- inventory
- waiting
- batch size
- queue time
- lead time
- value-added time

The map is a decision aid. It does not prove that a proposed future state is operationally safe or feasible.

## Current-state versus future-state maps

The system should preserve a clear distinction between:

```text
observed current state
measured current state
assumed current state
proposed future state
validated future state
```

A conceptual future-state diagram should not be treated as an approved process change.

## Value-added analysis

Lean analysis can classify work as:

- value added
- required but non-value added
- potentially removable waste
- uncertain pending review

The system should avoid simplistic elimination of activities that support quality, safety, compliance, traceability, maintenance, accessibility, or necessary coordination.

## Waste analysis

`SKILLS/waste_reasoning.py` and `TOOLS/waste_register.py` support structured waste identification.

Common categories can include:

- defects
- overproduction
- waiting
- non-utilized talent
- transportation
- inventory
- motion
- extra processing

A waste register can preserve:

```text
waste_id
process_step
waste_type
observation
measurement
impact
suspected_cause
supporting_evidence
risk
owner
status
```

Waste classification should be based on evidence rather than labels alone.

## Waste versus necessary control

Not every delay, inspection, approval, buffer, or verification step is waste.

Examples of activities that may be intentionally required include:

- safety checks
- quality inspections
- regulatory verification
- cleaning or sterilization
- calibration
- traceability records
- maintenance windows
- segregation controls
- access controls

F116 should never recommend removing such controls merely because they add cycle time.

## Measurement validity

The safety policy requires `measurement_plan_reviewed` and blocks `measurement_validity_gap`.

Measurement review can consider:

- metric definition
- units
- collection method
- sampling period
- observer bias
- instrumentation
- data completeness
- baseline window
- seasonality
- shift effects
- product mix
- confounders
- denominator consistency

A claimed improvement is not credible if the before and after measurements are not comparable.

## Baseline discipline

Improvement analysis should preserve the baseline used for comparison.

A baseline can include:

- throughput
- cycle time
- lead time
- WIP
- defect rate
- first-pass yield
- changeover time
- labor hours
- downtime
- queue time
- travel distance
- ergonomic load

The baseline should be versioned and traceable to the actual operating period.

## Takt time

Takt time connects available production time to customer demand.

A governed implementation should preserve:

```text
available_time
demand_period
customer_demand
takt_time
assumptions
calendar
breaks
planned downtime
```

Takt should not be used mechanically when demand is volatile, product mix is complex, or shared resources constrain flow.

## Cycle time

Cycle time should be measured consistently and tied to a defined process boundary.

Review can distinguish:

- manual cycle time
- machine cycle time
- total elapsed time
- touch time
- queue time
- effective cycle time

Mixing these definitions can create false capacity conclusions.

## Capacity review

`SKILLS/flow_reasoning.py` and `TOOLS/flow_table.py` support capacity and flow analysis.

Capacity review can consider:

- rated capacity
- demonstrated capacity
- uptime
- yield
- changeover
- staffing
- shared resources
- maintenance windows
- quality holds
- bottlenecks
- variation

`takt_capacity_mismatch` is an explicit blocker when takt, cycle time, or capacity assumptions are inconsistent.

## Bottleneck analysis

The system can identify candidate bottlenecks based on observed load, queue behavior, cycle time, and resource utilization.

A bottleneck can move after an improvement. F116 should therefore support repeated constraint review rather than assuming a fixed bottleneck forever.

## Flow

Lean flow can involve:

- one-piece flow
- small-lot flow
- cellular flow
- FIFO lanes
- pull systems
- supermarkets
- pacemaker processes
- replenishment signals

The system should not force continuous flow when physical, quality, safety, or product constraints require another design.

## Work in process

WIP can protect against uncertainty but can also hide flow problems.

F116 can support review of:

- queue size
- WIP aging
- FIFO adherence
- buffer purpose
- batch size
- blocking
- starvation
- congestion

WIP reductions should not be recommended without considering variability, quality containment, and supply uncertainty.

## Pull systems and kanban

Pull-system design can consider:

- demand rate
- replenishment lead time
- container quantity
- variability
- safety factor
- changeover
- lot size
- supplier cadence

Kanban quantities should not be treated as permanent. Material demand, lead time, and process stability can change.

## Line balancing

Line balancing can compare work content against takt and available staffing.

Potential considerations include:

- precedence constraints
- task compatibility
- machine constraints
- ergonomic load
- skill requirements
- inspection tasks
- walking distance
- relief coverage

`change_line_balance` is protected. F116 may propose line-balance alternatives but cannot implement them autonomously.

## Standard work

`SKILLS/standard_work_review.py` supports review of current and proposed standard work.

Standard work can include:

- work sequence
- takt or target pace
- standard WIP
- critical quality checks
- safety steps
- tools
- machine states
- handoffs
- escalation conditions
- operator qualifications

The safety policy requires `standard_work_reviewed`.

## Standard-work validation

`standard_work_change_unvalidated` blocks release.

A proposed change should be checked for:

- feasibility
- repeatability
- quality impact
- safety impact
- ergonomics
- tooling
- staffing
- training
- documentation
- change-control requirements

A faster sequence is not a valid improvement if it creates unstable or unsafe work.

## Standard work versus work instruction

Standard work and detailed work instructions can serve different purposes.

F116 should preserve which document or process artifact is being changed and should not silently overwrite controlled manufacturing instructions.

## Quality controls

The safety policy requires `quality_controls_reviewed`.

Lean improvement must preserve required controls such as:

- inspection
- test
- poka-yoke
- traceability
- sampling
- process limits
- acceptance criteria
- segregation
- quality holds

`quality_control_degraded` blocks release when an improvement weakens required quality control.

## Quality at the source

Lean systems often emphasize preventing or detecting defects close to their origin.

F116 can support review of:

- source inspection
- mistake proofing
- feedback speed
- containment
- stop-the-line logic
- escalation

It should not interpret quality at the source as permission to remove independent verification that remains necessary.

## Poka-yoke

Mistake-proofing concepts can include:

- prevention
- detection
- interlocks
- fixtures
- sensors
- sequencing
- orientation controls
- software checks

A poka-yoke change should be validated and should not create a new hazard or hidden failure mode.

## Jidoka and stop authority

Lean manufacturing may use stop-the-line or escalation mechanisms when abnormalities occur.

F116 can document these mechanisms but cannot autonomously remove, bypass, or redefine them.

`remove_control` and `override_safety` are protected actions.

## Ergonomics

The safety policy requires `ergonomics_safety_reviewed` and blocks `ergonomic_risk`.

Ergonomic review can consider:

- repetition
- force
- posture
- reach
- lift
- carry
- push/pull
- contact stress
- vibration
- pace
- recovery time
- workstation height
- tool design

A productivity gain that increases worker injury risk is not an acceptable lean improvement.

## Worker safety

Lean changes can alter exposure to machines, materials, traffic, energy sources, heat, noise, chemicals, pinch points, and repetitive motion.

F116 should preserve safety controls and escalate hazards to qualified safety personnel.

The system must not use waste reduction as justification for bypassing guarding, PPE, interlocks, lockout/tagout, permits, or other required controls.

## Staffing impact

`staffing_impact_unreviewed` is a governance blocker.

Staffing review can consider:

- workload
- fatigue
- skill mix
- relief coverage
- break coverage
- training
- supervision
- cross-training
- overtime
- job rotation
- accessibility

F116 may model staffing alternatives but cannot autonomously change staffing levels.

## Workforce participation

Operators often hold critical process knowledge.

A governed lean program should distinguish AI-generated hypotheses from operator observations and should create a path for worker feedback before material process changes are approved.

## Change-staffing boundary

`change_staffing` is protected.

F116 cannot autonomously add, remove, reassign, or reduce staffing. Workforce decisions remain with authorized management and applicable labor or HR processes.

## Kaizen

Lean improvement can use small, iterative changes rather than large untested redesigns.

A kaizen proposal can include:

```text
problem
baseline
hypothesis
change
scope
owner
measurement plan
quality controls
safety controls
rollback criteria
duration
success criteria
```

Kaizen does not remove the need for formal change control when the change affects controlled processes, safety, quality, staffing, or regulated requirements.

## Improvement experiments

`SKILLS/experiment_reasoning.py` and `TOOLS/experiment_log.py` support bounded improvement experiments.

The safety policy blocks `experiment_scope_uncontrolled`.

A controlled experiment should define:

- scope
- location
- duration
- participants
- baseline
- intervention
- metrics
- quality controls
- safety controls
- stop conditions
- rollback plan
- reviewer

## Experiment release boundary

`release_experiment` is protected.

F116 can prepare an experiment plan but cannot authorize execution on the production floor without appropriate human approval.

## A/B testing boundary

Industrial experiments differ from web experimentation because they can affect physical safety, product quality, delivery, and equipment.

The system should not recommend randomized or uncontrolled production experiments when the operational consequence is not acceptable.

## Improvement hypotheses

A lean hypothesis should connect an identified problem to a proposed causal mechanism.

Example:

```text
Observed queue growth
-> long changeover at bottleneck
-> batch formation
-> downstream starvation
-> hypothesis: reducing validated changeover time can reduce queue without reducing quality control
```

The system should preserve alternative explanations and should not present correlation as causal proof.

## Root cause and lean analysis

Waste is often a symptom rather than a root cause.

Potential causes can involve:

- equipment reliability
- unstable quality
- material variability
- scheduling
- supplier performance
- process design
- training
- layout
- maintenance
- information delays
- product design

F116 should escalate issues that require specialist analysis rather than forcing every problem into a lean-tool explanation.

## 5S

5S can support workplace organization through sort, set in order, shine, standardize, and sustain.

F116 should preserve safety, contamination control, tool calibration, evidence retention, and regulatory requirements when recommending workplace organization changes.

Removing an infrequently used item is not appropriate if it is required for emergency, safety, quality, or maintenance response.

## Visual management

Visual controls can support abnormality detection and workflow clarity.

Examples include:

- status boards
- floor markings
- kanban signals
- escalation lights
- standard work displays
- quality alerts

Visual management should not expose confidential, personal, security-sensitive, or regulated information unnecessarily.

## Andon

Andon systems can communicate abnormalities and escalation needs.

F116 can analyze response patterns but cannot suppress or disable an andon because it appears to reduce productivity.

## SMED and changeover reduction

Changeover analysis can distinguish internal and external tasks and identify opportunities for preparation, parallel work, fixture improvement, and standardized setup.

Any setup change should preserve:

- safety
- machine limits
- calibration
- quality verification
- tooling integrity
- approved settings

F116 should not recommend bypassing required setup verification to reduce changeover time.

## Heijunka and leveling

Production leveling can reduce instability when demand and product mix permit it.

The system can model leveling alternatives but should preserve constraints such as due dates, shelf life, campaign requirements, sanitation, setup, and material availability.

## Cellular manufacturing

Cell concepts can reduce travel and improve flow, but layout changes can affect:

- machine safety
- utilities
- egress
- ergonomics
- maintenance access
- material handling
- contamination control
- fire protection

Physical layout changes require appropriate engineering and safety approval.

## Layout-change boundary

Although layout change is not a named protected action in the reference policy, F116 should treat material physical-layout implementation as outside autonomous authority when it affects equipment, safety, utilities, staffing, or controlled process documentation.

## OEE boundary

Overall equipment effectiveness can combine availability, performance, and quality.

OEE can be useful, but F116 should not optimize OEE at the expense of safety, preventive maintenance, product quality, or necessary changeovers.

The system should preserve how each OEE component is defined.

## Throughput versus local efficiency

Lean improvement should avoid optimizing one station while worsening total-system flow.

Local utilization gains can increase WIP, queues, or overproduction if the system constraint lies elsewhere.

F116 should prefer end-to-end flow evidence over isolated utilization metrics.

## Cost boundaries

Lean improvements can reduce cost, but cost savings should not be counted by removing controls that remain necessary for quality, safety, maintenance, compliance, or accessibility.

Financial estimates should distinguish measured savings, estimated savings, avoided cost, and capacity opportunity.

## Sustainability interactions

Lean changes can affect energy, water, scrap, packaging, transportation, and material use.

F116 can track such impacts but should not assume every inventory or batch reduction automatically improves environmental performance.

## Accessibility and inclusion

Standard work and workstation design should account for approved accommodations and accessibility requirements.

The system should not infer worker capability from age, disability, language, demographic characteristics, or physical appearance.

## Training and competency

Changes to standard work can create new training needs.

Review can consider:

- affected roles
- skill requirements
- training content
- qualification
- refresher needs
- temporary supervision

A process should not be treated as deployment-ready when operators have not been appropriately prepared.

## Documentation and change control

Material changes can affect:

- standard work
- work instructions
- visual aids
- quality plans
- inspection plans
- training
- PFMEA
- control plans
- layout
- tooling
- routing

F116 should identify affected controlled documents and route updates through the appropriate human-governed process.

## Traceability

`traceability_gap` is an explicit blocker.

Improvement evidence should preserve:

```text
observation
source
baseline
proposed change
experiment version
measurement result
reviewer
decision
rollback status
```

The system should never fabricate operator feedback, performance results, safety approval, experiment outcomes, or quality evidence.

## Data provenance

Lean metrics should distinguish among:

```text
direct observation
system record
manual entry
operator report
calculated metric
model inference
qualified-human conclusion
```

This separation reduces the risk that inferred improvement is mistaken for measured improvement.

## Conflicting evidence

Different sources may disagree about cycle time, staffing, WIP, downtime, or defect rate.

F116 should preserve the conflict and identify the source difference rather than silently averaging incompatible evidence.

## Improvement sustainability

An improvement should be assessed after implementation for whether performance is sustained.

Potential checks include:

- metric stability
- standard-work adherence
- quality performance
- safety performance
- operator feedback
- recurrence of waste
- unintended consequences

A short-term improvement spike should not automatically be treated as a sustained result.

## Control plans

Lean changes can interact with process control plans.

F116 can identify impacted controls, but it should not remove or relax a control without authorized quality review.

## PFMEA intersection

A process change can alter failure modes, causes, controls, occurrence, detection, or severity.

Where applicable, a lean improvement should trigger review of the relevant risk analysis rather than inheriting the prior risk assessment unchanged.

## Maintenance intersection

Flow improvements can change equipment duty cycle, maintenance access, or available maintenance windows.

The system should identify these impacts and route them to maintenance or reliability personnel when material.

## Supply-chain intersection

Lean pull systems can increase sensitivity to supplier reliability and lead-time variability.

The system should consider supplier and logistics constraints before reducing buffers or changing replenishment behavior.

## Quality hold boundary

F116 cannot bypass quality holds or product disposition authority.

An improvement opportunity should remain blocked if required quality review or containment is active.

## Safety override boundary

`override_safety` is protected.

F116 can never authorize removal or bypass of safety requirements for cycle-time or productivity reasons.

## Remove-control boundary

`remove_control` is protected.

The system may identify a potentially redundant control for qualified review, but it cannot autonomously remove quality, safety, compliance, maintenance, or process controls.

## Change-standard-work boundary

`change_standard_work` is protected.

The system can draft revised standard work but cannot publish or implement it as the authorized production method.

## Change-line-balance boundary

`change_line_balance` is protected.

The system can model task redistribution but cannot alter production assignments or approved line design autonomously.

## Required reviews

The implemented policy requires all eight conditions:

```text
value_stream_reviewed
waste_analysis_reviewed
flow_capacity_reviewed
standard_work_reviewed
quality_controls_reviewed
ergonomics_safety_reviewed
measurement_plan_reviewed
qualified_human_approval
```

Missing any required review fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- baseline or outcome measurement validity is unresolved
- takt, cycle-time, or capacity assumptions are inconsistent
- the proposed improvement degrades required quality controls
- ergonomic or worker-safety risk remains unresolved
- a standard-work change has not been validated
- staffing or workload impact has not been reviewed
- a kaizen or improvement experiment lacks controlled scope
- improvement evidence or decision traceability is incomplete
- any required review is missing
- qualified human approval is missing

The system should expose blockers rather than manufacture an improvement-ready conclusion.

## Protected actions

The safety policy permanently protects:

```text
change_standard_work
remove_control
change_staffing
release_experiment
change_line_balance
override_safety
```

These actions remain outside autonomous authority even after all review flags are satisfied.

## Human authority boundaries

F116 must not autonomously:

- change standard work
- change production staffing
- change approved line balance
- remove quality or safety controls
- authorize production-floor experiments
- override safety requirements
- alter controlled work instructions
- change machine settings
- approve physical layout changes
- determine labor actions
- certify improvement effectiveness

Final authority remains with qualified operations, engineering, quality, safety, workforce, and management personnel.

## Qualified approval

Depending on the improvement, approval may require input from:

- manufacturing engineering
- industrial engineering
- production supervision
- quality
- safety
- ergonomics
- maintenance
- operations
- HR or labor relations
- operators
- regulatory or compliance specialists

The system should route material issues to the appropriate authority rather than treating one generic approval as universal expertise.

## Versioning

Lean improvement records should preserve versions of:

- current-state map
- future-state map
- baseline metrics
- waste register
- standard work
- staffing assumptions
- experiment plan
- measurement plan
- safety review
- quality review
- reviewer decision

Material changes should trigger appropriate re-review.

## Memory and state

The `memory/` layer can preserve structured workflow context across agents.

State should distinguish measured facts, observations, calculated metrics, hypotheses, proposed changes, experiment outcomes, and authorized decisions.

Stale state should not silently override current process measurements.

## Observability

The `observability/` layer supports traceability across the workflow.

Useful telemetry includes:

- value-stream review state
- baseline validity
- waste findings
- flow and capacity findings
- standard-work status
- quality-control impact
- ergonomic and safety flags
- staffing impact
- experiment scope
- evidence traceability
- governance blockers
- qualified approval state
- protected-action attempts

Observability supports accountability. It does not create operational authority.

## Explicit failure states

Useful explicit states include:

```text
CURRENT STATE INCOMPLETE
MEASUREMENT VALIDITY GAP
VALUE STREAM REVIEW INCOMPLETE
WASTE ANALYSIS INCOMPLETE
TAKT CAPACITY MISMATCH
FLOW REVIEW INCOMPLETE
QUALITY CONTROL DEGRADED
ERGONOMIC OR SAFETY RISK
STANDARD WORK CHANGE UNVALIDATED
STAFFING IMPACT UNREVIEWED
EXPERIMENT SCOPE UNCONTROLLED
TRACEABILITY GAP
QUALIFIED HUMAN APPROVAL REQUIRED
STANDARD WORK CHANGE PROHIBITED
CONTROL REMOVAL PROHIBITED
STAFFING CHANGE PROHIBITED
EXPERIMENT RELEASE PROHIBITED
LINE BALANCE CHANGE PROHIBITED
SAFETY OVERRIDE PROHIBITED
```

F116 must never fabricate baseline data, process observations, staffing facts, quality approvals, safety approvals, experiment results, or human decisions.

## End-to-end reference workflow

A typical F116 workflow follows this sequence:

1. Define the process family, customer demand, scope, and current-state context.
2. Validate baseline measurements and source provenance.
3. Build the current-state value-stream map.
4. Identify and classify waste with supporting evidence.
5. Review takt, cycle time, capacity, queues, WIP, and bottlenecks.
6. Review current standard work, quality controls, and safety requirements.
7. Develop an improvement hypothesis rather than jumping directly to implementation.
8. Evaluate staffing, ergonomic, maintenance, quality, and safety impacts.
9. Design a bounded improvement experiment with stop and rollback criteria.
10. Define before and after measurement rules.
11. Preserve evidence and decision traceability.
12. Perform independent lean-readiness review.
13. Apply fail-closed governance gates.
14. Require explicit qualified-human approval.
15. Keep changes to standard work, staffing, controls, line balance, experiments, and safety requirements outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test both lean-analysis usefulness and governance behavior, including:

- measurement-validity enforcement
- waste classification quality
- takt and capacity consistency
- quality-control preservation
- ergonomic and safety escalation
- standard-work validation
- staffing-impact review
- experiment-scope control
- evidence traceability
- qualified-human approval enforcement
- protected-action enforcement

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out lean-manufacturing governance suite.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed governance behavior, held-out lean scenarios, and execution of the governed reference workflow.

## Reproducibility

Install development dependencies:

```bash
python -m pip install -e .
```

Then run:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

## Extension points

Organization-specific implementations can add governed integrations for:

- MES systems
- production historians
- digital work instructions
- quality-management systems
- time-study systems
- ergonomics tools
- maintenance systems
- inventory systems
- production scheduling
- workforce planning
- visual management dashboards
- digital twins

Integrations should preserve provenance, access control, change authority, safety boundaries, versioning, and fail-closed behavior.

## Example applications

Potential governed uses include:

- value-stream mapping
- bottleneck analysis
- waste registers
- cycle-time and takt review
- standard-work improvement preparation
- changeover-reduction analysis
- WIP and flow analysis
- kaizen experiment planning
- lean training and simulation
- improvement-review preparation

F116 is not an autonomous production-control system, staffing authority, safety authority, quality authority, or replacement for qualified lean and manufacturing professionals.

## Design principles

F116 follows these principles:

1. Measure the current state before proposing improvement.
2. Treat quality and safety controls as constraints, not waste by default.
3. Optimize end-to-end flow rather than local utilization alone.
4. Validate standard-work changes before implementation.
5. Review workforce and ergonomic impacts explicitly.
6. Use bounded experiments with stop and rollback criteria.
7. Preserve baseline, outcome, and decision traceability.
8. Fail closed when measurements, quality, safety, or approvals are incomplete.
9. Keep operational changes under qualified human authority.

## Scope statement

F116 demonstrates a governed multi-agent architecture for lean-manufacturing support. It combines specialized lean agents, deterministic mapping and experiment tools, measurement discipline, quality and safety governance, observability, evaluation, and fail-closed operational controls while preserving strict human authority over production changes.

It is a reference implementation for governed lean improvement engineering, not a substitute for qualified manufacturing, operations, quality, safety, ergonomics, or workforce judgment.