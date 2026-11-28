# Verification and run review

English | [简体中文](../zh-CN/templates/VERIFICATION.md)

- Task and scope: [reference].
- Source revision and working-tree modifications: [values].
- Build artifact and actual loaded version: [values or reason not applicable].
- Environment, fixture revision, run ID, and time window: [values].
- Model and configuration revision if relevant: [values, excluding secrets].

## Checks

| Check | Working directory and exact command | Outcome | Evidence | Limitation |
| --- | --- | --- | --- | --- |
| [check] | [command] | [passed/failed/blocked/not run] | [artifact] | [scope] |

For defects, identify the new regression file and before/after result. Separate pre-existing failures from new regressions; do not automatically waive either.

## Runtime evidence

- Reached stages and first divergence: [facts].
- Request acknowledgement, verified effect, terminal outcome, and saved output: [separate evidence].
- Output correctness, completeness, duplicates, and resource ownership: [checks].
- Recovery, cancellation, latency, and resource use: [measurements or evidence gaps].
- Resources cleaned up and unresolved effectful actions: [state].

## Browser test and repair iterations

If the web profile is adopted, record setup verification, approved test URL/environment, test identity, browser reservation, and the finite repair budget. Keep secrets and private raw data outside public evidence.

| Iteration | Application revision | Tool/runtime version and run ID | Acceptance cases and expected/actual outcomes | Defect and owner | Regression and repair | Retest result |
| --- | --- | --- | --- | --- | --- | --- |
| [initial/repair number] | [loaded build] | [versions and ID] | [case-level evidence] | [reference or none] | [file and checks] | [pass/fail/blocked] |

State remaining budget, unresolved effects, user handoffs, unexecuted cases, and task-owned resource cleanup. A connection check is not application acceptance; browser success is not a replacement for the new defect regression.

## Findings

| Priority | Classification | Evidence | Invariant and owner | Repair scope | Regression and acceptance |
| --- | --- | --- | --- | --- | --- |
| [priority] | [confirmed/hypothesis/evidence gap] | [same-run reference] | [values] | [bounded action] | [check] |

If no issue was observed, state the coverage and unverified areas. Do not invent optimization work to fill this table.

## Gate decisions

| Gate | Decision | Evidence or reason | Decision-maker | Follow-up |
| --- | --- | --- | --- | --- |
| [G0–G7] | [PASS/FAIL/BLOCKED/NOT APPLICABLE/EXCEPTION] | [reference] | [role] | [owner and deadline] |

Record any exception's unmet condition, risk, compensating evidence, explicit authorization, and closure criterion.

## Delivery status

State separately whether the work is implemented, verified, integrated, or released. Include remaining limits and the next action, if any.
