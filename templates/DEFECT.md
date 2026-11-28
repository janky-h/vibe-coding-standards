# Defect investigation

English | [简体中文](../zh-CN/templates/DEFECT.md)

- Defect ID and expected requirement: [reference].
- Source revision, loaded build, run ID, time window: [values].
- Actual versus expected behavior and impact: [description].
- Minimal reproduction and sanitized fixture: [steps and reference].

## Causal chain

| Failure evidence | Confirmed root cause | Broken invariant | Correct owning module |
| --- | --- | --- | --- |
| [event or artifact] | [supported explanation] | [lasting rule] | [owner] |

Separate hypotheses and evidence gaps from confirmed facts. If the root cause is not established, specify the next bounded diagnostic step before implementation.

## Architecture review

- End-to-end call and data flow: [description].
- Identity, state lifetime, and resource ownership: [description].
- Adjacent callers and equivalent entry points: [comparison].
- Normal, retry, recovery, cancellation, and replay risks: [findings].
- Coupling removed and scope deliberately excluded: [explanation].

## Fix and verification

- Corrective change and owner: [description].
- New regression file and triggering condition: [path and fixture].
- Assertion proving the invariant: [observable behavior].
- Before-fix failure and after-fix success: [commands and results].
- If before-fix execution is unsafe or unavailable: [reason, original evidence, and coverage explanation].
- Real integration boundary and shared-fixture checks: [evidence].
- Runtime trial and artifact identity when applicable: [evidence].
- Remaining limits, follow-up owner, and gate decision: [record].
