# Working on this standards project

English | [简体中文](zh-CN/AGENTS.md)

This repository contains engineering guidance, examples, and adoption templates. It is not an application workspace.

- Read `README.md` and the affected document before editing. The normative rules live in `docs/standard.md` and `docs/quality-gates.md`.
- Keep core principles independent of any source organization, individual, product, internal service, or model vendor. Use synthetic examples. The explicitly requested dsphere-agent and DSphere Browser integration may name its public tools and official installation sources; this exception does not permit private configuration or source material.
- Never include private source excerpts, internal URLs, personal paths, production traces, credentials, customer data, or private repository history.
- Keep requirements distinct from recommendations. Explain specialized terms for developers new to architecture.
- Update templates and examples when a normative rule changes. Preserve existing rule IDs; document replacements in `CHANGELOG.md`.
- Do not claim a document check verifies product behavior or replaces architecture review.
- Run `python3 scripts/check_kit.py` after changes. Review the complete diff and publication checklist before release.
- Keep changes to this standalone project. Do not modify unrelated repositories.
- Parallel agents are optional. Delegate only when authorized, assign disjoint scopes, and integrate through one designated owner.
- Do not push, publish, send messages, or choose a remote destination without authorization. Preserve other contributors' work.
