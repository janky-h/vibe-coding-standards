# Product brief

English | [简体中文](../zh-CN/templates/PRODUCT-BRIEF.md)

Template: replace bracketed fields. Mark irrelevant sections “Not applicable” with a reason. No implementation-changing question may remain unresolved at readiness.

## Identity and decision

- Feature ID, title, status: [values].
- Product decision-maker and technical owner: [roles].
- Code baseline and brief revision: [values].
- Authoritative location and mirror verification, if used: [references and result].

## Problem and scope

- Users, context, and current problem: [evidence].
- Goals and observable success measures: [values].
- In scope and out of scope: [boundaries].
- Affected entry points and compatibility: [behavior changes].

## Use cases and permissions

| Use case | Actor | Preconditions | Main flow | Failure or alternative | Requirement |
| --- | --- | --- | --- | --- | --- |
| UC-01 | [role] | [state] | [steps] | [behavior and recovery] | FR-01 |

| Action or resource | Allowed roles | Conditions | Denied behavior |
| --- | --- | --- | --- |
| [action] | [roles] | [ownership or tenant rules] | [UI and API response] |

## Requirements and rules

| Requirement | Behavior | Priority | Rule or constraint | Acceptance |
| --- | --- | --- | --- | --- |
| FR-01 | [observable behavior] | [critical/important/optional] | [limits, defaults, precedence] | AC-01 |

Describe duplicates, concurrent changes, units, precision, time zones, lifecycle, deletion, and historical-data meaning where applicable.

## Interface specification

Repeat for each page, dialog, drawer, wizard step, and important card. For no user interface, explain why this section is not applicable.

### UI-01 [name]

Embed a real low-fidelity sketch here, labeled UI-01. Show layout, hierarchy, primary and secondary actions, element IDs, and field IDs. Add variants for states with materially different controls or layout.

| Element or field | Meaning and text | Default and source | Visibility and permission | Enablement and validation | Interaction and feedback |
| --- | --- | --- | --- | --- | --- |
| E-01 / F-01 | [value] | [value] | [conditions] | [rules and timing] | [success, failure, linkage] |

| State | Trigger | Display | Available action | Data retained and recovery |
| --- | --- | --- | --- | --- |
| [empty/loading/normal/partial/failed/unauthorized/canceled] | [condition] | [content] | [action] | [rule] |

Specify submit, duplicate submit, cancel, close, back, refresh, conflict, keyboard, focus, accessibility, and localization behavior as applicable.

## Data and operational requirements

- Objects, relationships, source of truth, persistence, retention, export, and deletion: [rules].
- Authorization, privacy, audit, and diagnostic boundaries: [rules].
- Performance, scale, reliability, accessibility, and compatibility: [measurable thresholds].
- Dependencies and unavailable-service behavior: [rules].
- Failure, interruption, retry, unknown outcomes, and recovery: [rules].
- Rollout, migration, monitoring, stop conditions, and rollback or forward repair: [procedure].

## Acceptance and decisions

| Acceptance | Use case and requirement | Given | When | Then | Verification method |
| --- | --- | --- | --- | --- | --- |
| AC-01 | UC-01 / FR-01 | [state] | [action] | [observable result] | [test or runtime check] |

| Open question or risk | Impact | Decision owner | Deadline | Resolution |
| --- | --- | --- | --- | --- |
| [item] | [affected scope] | [role] | [date] | [decision or blocker] |

- Readiness decision, decision-maker, and evidence: [record].
- Linked design, tasks, and verification: [references].
