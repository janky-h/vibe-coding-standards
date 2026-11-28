# Privacy and publication checklist

English | [简体中文](../zh-CN/docs/publication.md)

Publish a deliberately assembled public project. Removing a company name from prose is insufficient if filenames, images, archives, metadata, or Git history still identify private work.

## Content review

- Use original, generalized explanations and synthetic examples.
- Except for explicitly approved public integration names and official sources (here, dsphere-agent and DSphere Browser), remove organization and product names, private domains, employee identities, email addresses, customer names, account IDs, internal issue links, and personal filesystem paths.
- Remove internal architecture fingerprints that have no teaching value: proprietary method names, deployment topology, private package registries, environment values, unpublished benchmarks, and operational exceptions.
- Exclude credentials, tokens, cookies, real logs, customer records, screenshots, recordings, and raw diagnostic artifacts.
- Review code blocks, link targets, fixtures, comments, document properties, filenames, and embedded assets as well as visible paragraphs.
- Describe useful vendor-specific policies in neutral terms. Do not claim a particular product's constraints are universal engineering laws.

## Package review

1. Run `python3 scripts/check_kit.py` from the project directory.
2. Manually inspect all release files. The checker only detects selected patterns; it cannot prove anonymity or ownership rights.
3. Confirm language parity, local links, and the MIT license. Keep required third-party notices for any separately licensed material that you intentionally include.
4. Package only reviewed files. Exclude private notes, caches, credentials, build artifacts, editor state, and unrelated directories.
5. If creating a public repository, start from the reviewed files and a clean history. Do not copy private `.git` data or push a private repository's history.
6. Inspect the final archive or repository tree, including hidden files, before publishing to the authorized destination.

This project contains reusable guidance and synthetic examples. Its checks do not certify that a future contribution is free of private information. Publication is a separate authorized action from preparing local files.
