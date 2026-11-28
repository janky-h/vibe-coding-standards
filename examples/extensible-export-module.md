# Add an export format without rewriting the gateway

English | [简体中文](../zh-CN/examples/extensible-export-module.md)

This synthetic example applies the [stable-core rules](../docs/extensible-architecture.md). It describes a design and the evidence a real project needs, not an implemented exporter in this repository.

## Before

An application exports reports as CSV. Adding JSON requires edits to an API method switch, an agent-tool switch, a job dispatcher, and a file-save switch. Each layer has its own list of export methods. A new method sometimes appears in discovery but fails when the worker's list is not updated.

The defect is distributed ownership of routing and format decisions. Adding a fifth synchronized list would increase the problem.

## After

The report-export application owns authorization to access the report, the job lifecycle, persistence through an artifact port, and the final saved-result receipt. Format modules own encoding and format-specific validation. A generic gateway resolves declared operations and passes them to that application owner.

```text
features/report-export/
  application/         authorize, execute, persist, verify
  formats/
    csv/               declaration, encoder, format tests
    json/              declaration, encoder, format tests
  test/                cross-format application and contract tests
core/
  capability-contract  neutral declaration and operation interfaces
  gateway              generic validation and dispatch
composition/
  modules              explicit approved registrations
adapters/
  artifacts            storage implementation behind the artifact port
```

The names are illustrative. Logical responsibilities matter more than creating these exact folders.

A reviewed JSON module declares a semantic ID such as `reports.export.json`, contract version, closed input schema, typed result schema, required permissions, write risk, budgets, and a binding to the existing export application configured with the JSON encoder. Storage locations and credentials are not external inputs; the operation returns an authorized logical artifact reference.

Registration constructs the operation with injected ports. The generic gateway checks the current declaration and trusted host policy. The application checks report ownership, uses the encoder, writes through the artifact port, and verifies the saved receipt. Neither gateway nor UI decides what “saved” means.

## Expected diff

| File or responsibility | Expected change |
| --- | --- |
| JSON module and declaration | Add the encoder, format rules and metadata |
| Feature tests | Add JSON correctness and integration coverage |
| Composition registration | Register the approved module once |
| Generated catalog or schema projection | Regenerate from the declaration, if the project generates these |
| Export selection UI | Add or display the supported option, if this UI is in scope |
| Gateway, transport and artifact-storage mechanism | No format-specific branch |
| Shared export lifecycle | Reuse unchanged unless evidence shows a missing shared contract |

A UI may need a dedicated form; declarative discovery does not imply that every feature must use a generated UI. A storage adapter may change if the required stream or size contract genuinely changes. Record that as a port or core change with compatibility evidence, not as a normal format registration.

## Verification that would be required

1. Register a test format through the actual composition path and invoke it through the generic gateway. The core implementation is unchanged.
2. Verify discovery and dispatch use the same authoritative declaration; reject duplicate IDs, unknown methods, invalid input and denied report access before encoding or saving.
3. Exercise the real application-to-artifact boundary. A save failure cannot become a successful export; replay of an idempotent request cannot create a second artifact.
4. Confirm typed output remains intact, including a legitimate business field named `data` if the contract contains one.
5. Rerun CSV cases and compare UI/API/agent business outcomes through the same owner. Validate stale catalog rejection only if discovery is dynamic.
6. Review the diff against the expected footprint. Any new format-specific infrastructure branch fails the architecture gate until the ownership issue is resolved.

Adding a streaming format later might reveal a real missing streaming port. Evolve that shared contract deliberately, migrate affected adapters, and test backpressure, cancellation and cleanup. “Stable core” is not a reason to route around a necessary design change.
