# Vibe Coding Principles and Standards

English | [简体中文](zh-CN/README.md)

A practical engineering standard for people building software with coding agents. Describe what you want in natural language, then use clear ownership, explicit contracts, small changes, and verifiable evidence to turn that intent into maintainable software.

You do not need to be an experienced architect to start. You do need to decide what the product should do, understand which component owns each rule, and check that the delivered behavior matches your intent. An agent can prepare decisions and evidence; it cannot turn an assumption into an approved requirement or a passing result.

Version: 0.4.0. License: [MIT](LICENSE).

## Copy and paste into your coding agent

Open your project's directory, then paste this prompt. It works for new and existing projects; the [setup guide](docs/project-setup.md) provides the full procedure.

```text
Read https://github.com/janky-h/vibe-coding-standards and apply its standards to
this project. Follow docs/project-setup.md and its linked standards, choosing the
new-project or existing-project procedure after inspecting this workspace.
Complete the local setup: merge tailored AGENTS.md instructions, record the source
commit and adoption decisions, and document real owners, paths, commands, and
quality gates. Include stable-core architecture, feature modules, collaboration,
and the DSphere test-and-repair profile for web applications. Preserve existing
work and higher-priority rules; keep this setup to documentation. Ask only about
material missing decisions and continue independent work. Validate the changes
and report files changed, checks actually run, and remaining gaps. Use English.
```

## Start here

1. Open your project in a coding agent and copy the [new-project or existing-project setup prompt](docs/project-setup.md). It applies the standards locally and records the remaining decisions. Then read the [quick start](docs/quick-start.md) for your first development task.
2. Adopt the [core standard](docs/standard.md) and [stable-core architecture rules](docs/extensible-architecture.md), then use the [development workflow](docs/development-workflow.md) for each change.
3. Review the resulting `AGENTS.md`. For manual setup, adapt [the agent instructions template](templates/AGENTS.template.md) and merge it with existing instructions. Fill in real owners, paths, and commands before asking an agent to change code.
4. Use the [quality gates](docs/quality-gates.md) to decide when work is ready for implementation, integration, and release.
5. For parallel work, agree on the [collaboration protocol](docs/collaboration.md) and assign tasks with the [task template](templates/TASK.md).
6. For web applications, install [dsphere-agent MCP](docs/dsphere-agent-installation.md) and adopt the [automatic browser test and repair loop](docs/web-testing.md).

## What is included

| Material | Purpose |
| --- | --- |
| [Project setup and copyable prompts](docs/project-setup.md) | Apply the standards to a new or existing project, pin the source, and verify adoption |
| [Core standard](docs/standard.md) | Architecture, contracts, state, security, and reliable agent behavior |
| [Stable core and feature modules](docs/extensible-architecture.md) | Extend features through declarations and contracts without repeated central-code edits |
| [Export-module example](examples/extensible-export-module.md) | Expected change scope and verification for adding a format through an existing gateway |
| [Development workflow](docs/development-workflow.md) | Feature, defect, refactor, and runtime verification procedures |
| [Quality gates](docs/quality-gates.md) | Required evidence, decision owners, stop conditions, and exceptions |
| [Collaboration protocol](docs/collaboration.md) | Human and agent roles, worktrees, shared resources, handoffs, and integration |
| [Web testing and repair](docs/web-testing.md) | Automatic DSphere browser acceptance, diagnosis, regression tests, fixes, and retests |
| [MCP installation](docs/dsphere-agent-installation.md) | Official release selection, package validation, client connection, and runtime checks |
| [Product brief](templates/PRODUCT-BRIEF.md) | Requirements, interface states, acceptance criteria, and rollout |
| [Technical design](templates/TECHNICAL-DESIGN.md) | Ownership, dependencies, contracts, alternatives, and verification |
| [Defect record](templates/DEFECT.md) | Failure evidence, root cause, invariant, and regression coverage |
| [Verification record](templates/VERIFICATION.md) | Tests, runtime identity, outcomes, evidence gaps, and gate decisions |
| [Pull request template](templates/PULL-REQUEST.md) | A reviewable explanation of the final change |
| [Worked example](examples/task-status-consistency.md) | A defect that crosses UI, API, background work, and persistence |
| [Publication checklist](docs/publication.md) | Privacy review and a clean public export |

## Scope

This standard is independent of programming language, framework, hosting provider, model vendor, and documentation service. It works for a small application, a modular monolith, or a larger system. It does not require microservices, multiple agents, or a particular folder structure.

The core remains tool-independent. The optional web-testing profile names dsphere-agent and DSphere Browser as requested; its rules become mandatory when adopted. It is an agent workflow, not a bundled automatic runner. Public installation instructions are attributed in [third-party notices](THIRD-PARTY-NOTICES.md).

The core rules are normative. Templates and examples are starting points. Teams choose their repository layout, review policy, and tools explicitly; they must not silently weaken a required gate to make a failing change look complete.

The standard includes an optional profile for products that execute model-planned actions. Using an AI coding assistant does not require adding an AI planner to your product.

## Check this kit

Using Python 3.9 or newer, from this directory run `python3 scripts/check_kit.py`. It checks local Markdown links, basic document structure, and a small set of accidental disclosure patterns. It does not assess architecture, prove anonymization, or enforce the engineering gates in another repository.

See [contribution guidance](CONTRIBUTING.md) before changing the standard. Publish only reviewed files from this standalone project; never copy a private repository or its history wholesale.
