# Change description

English | [简体中文](../zh-CN/templates/PULL-REQUEST.md)

Describe the concrete problem and resulting behavior. Include a before/after example when it helps the reviewer.

- Requirement or defect record: [reference].
- Scope and responsible owner: [modules and behavior].
- Invariant restored or preserved: [statement].
- Contract, compatibility, migration, or security implications: [details or not applicable].

## Verification

| Check | Exact command and directory | Result |
| --- | --- | --- |
| [check] | [command] | [observed result] |

For a defect, name the new regression file, the original trigger, and the before/after evidence or explained limitation. Include runtime build identity where relevant and combined-revision verification after integration.

## Remaining risk and release

State unresolved limits, rollout and rollback requirements, and gate exceptions. Distinguish local verification from release. Link the final requirements, design, and verification records rather than recounting the chat history.
