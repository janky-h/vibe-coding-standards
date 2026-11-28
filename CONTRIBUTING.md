# Contributing

English | [简体中文](zh-CN/CONTRIBUTING.md)

Propose changes that help developers make better decisions and produce verifiable software. Keep the standard usable by a solo beginner as well as a team.

1. Explain the problem, affected rule IDs, and a concrete example.
2. Distinguish a universal invariant from a team preference or product-specific policy.
3. Update related gates, templates, and examples together.
4. Update both English and Simplified Chinese editions. Preserve matching rule and gate IDs and equivalent requirement strength.
5. Use synthetic examples. Do not contribute private source, customer data, internal links, credentials, or production evidence.
6. Run `python3 scripts/check_kit.py`, review the full diff, and follow the publication checklist.

Normative changes need a maintainer decision and a changelog entry. Preserve published identifiers; deprecate a rule explicitly rather than reusing its ID for a different meaning. Editorial changes must not quietly change MUST into SHOULD or narrow a gate.

The two language editions have equal intended meaning. If they disagree, report and resolve the discrepancy before relying on the affected rule; do not silently choose the weaker wording. The English MIT license text in `LICENSE` is the license distributed with both editions.

Only contribute material you have the right to distribute under the project's MIT license. Opening a contribution does not authorize publishing private upstream material.

Public integration documentation may name explicitly approved tools and official sources. Keep proprietary configuration and private identifiers excluded, preserve upstream notices for adapted material, and update both language editions when installation guidance changes.
