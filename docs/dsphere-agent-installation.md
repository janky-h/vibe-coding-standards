# Install dsphere-agent MCP for web testing

English | [简体中文](../zh-CN/docs/dsphere-agent-installation.md)

Install the **dsphere-agent skill and its local stdio MCP connector**, then connect it to **DSphere Browser** before adopting the [automatic web testing loop](web-testing.md). Installing the connector alone does not prove that a browser is connected.

This guide adapts the public [upstream installation and update guide](https://github.com/dsphere/dsphere-agent/blob/main/installation-guide.md). Source reviewed on 2026-11-27 at [revision 3c8f338](https://github.com/dsphere/dsphere-agent/blob/3c8f338f34a9fd887179ab89d421270671fd6798/installation-guide.md). Attribution and the upstream MIT license are in [third-party notices](../THIRD-PARTY-NOTICES.md). Read the live upstream guide before an actual installation; release selection, supported platforms, and client setup can change.

## 1 Prepare the browser and client

Use DSphere Browser on a supported Windows or macOS system and a coding client that supports local stdio MCP. Consult the current package for platform availability; this guide does not assume Linux support. Install the browser from the [official download page](https://work.dsphereai.com/download/index.html), with the [official website](https://www.dsphereai.com/) as the fallback entry point.

For agent-assisted setup, the upstream guide requires the person's agreement before opening the download page and leaves browser installer download and execution to the person. The skill may be prepared first, but browser registration and live validation must wait until the browser is installed.

Use the public HTTPS repository, even if you originally received an SSH repository address. Public installation does not require configuring an SSH key or handing credentials to the agent.

## 2 Give the installer a complete request

Paste this into your coding assistant:

> Install or update the dsphere-agent skill and local MCP connector using the official installation guide: https://github.com/dsphere/dsphere-agent/blob/main/installation-guide.md. Read the current instructions and release pointer. Tell me the installed and target versions, selected official source, platform, and configuration changes before replacing files. Preserve the previous working installation until verification succeeds. Follow the package's setup for my OS and coding client. Verify the actual connector, browser runtime, and online DSphere instance; report anything still needed before web testing.

This requests setup, not a browser test or application change. Subsequent test-and-fix authorization is configured separately in the adopting project's `AGENTS.md`.

## 3 Select and verify the release

The upstream production sources are:

| Source | Repository | Version pointer |
| --- | --- | --- |
| GitHub | [Public repository](https://github.com/dsphere/dsphere-agent) | [Current metadata](https://raw.githubusercontent.com/dsphere/dsphere-agent/main/latest-version.json) |
| Gitee | [Official mirror](https://gitee.com/dsphere/dsphere-agent-skills) | [Current metadata](https://gitee.com/dsphere/dsphere-agent-skills/raw/master/latest-version.json) |

Follow upstream's bounded source probes, select the successful faster official mirror, and allow only its documented single failover. Read fresh metadata for an explicit update check. Validate `version` as SemVer and require `tag` to equal `dsphere-agent-v<version>`. Read documentation from the default branch, but install the skill from that verified release tag, not from `main`.

Compare against the installed skill's version. Retain an equal or newer installation unless a migration or downgrade is explicitly requested. Upstream requires confirmation of the version and proposed changes before replacing files. Never silently update the tool during an ordinary product test.

## 4 Download only the needed platform and validate it

Use Git 2.25 or newer for the documented sparse checkout. Determine the OS architecture, including Apple Silicon running a translated shell and Windows OS architecture differing from shell bitness. Use the package's matching platform directory.

The following are upstream command shapes, not a script to paste before resolving placeholders. Replace every placeholder using the verified source, tag, platform, and a new staging directory:

```sh
git clone --depth 1 --filter=blob:none --no-checkout --branch 'dsphere-agent-v<version>' '<repository>' <download-directory>
git -C <download-directory> sparse-checkout set --no-cone 'skills/dsphere-agent/' '!skills/dsphere-agent/assets/native/*/' 'skills/dsphere-agent/assets/native/<platform>/'
git -C <download-directory> checkout
```

Use the exact HTTPS clone URL from upstream's source table. Do not prepend `/` to the sparse patterns. If the documented sparse method is unavailable, upstream permits a shallow tag clone; keep `--depth 1` and omit other platforms when installing. Do not clone the full binary release history.

Inspect the selected package and references before running its scripts. Install only its `skills/dsphere-agent/` directory through your client's supported skill installation mechanism; do not invent a client configuration path. Keep its skill, references, scripts, manifest, and matching native programs together. Do not download a separate native executable or borrow one from the browser installation.

With Node.js available, run in that skill directory:

```sh
node scripts/verify-package.mjs --platform <platform>
```

Require successful package verification. Without Node.js, follow upstream's manual checks for skill identity and version, program size and SHA-256 against `assets/native/manifest.json`, executable permissions, and release-channel consistency. Keep the previous verified installation on any mismatch. Upstream describes unsigned Windows binaries; inspect the official tag and manifest checks rather than substituting an unofficial executable, and never disable OS security controls.

## 5 Register the host and configure MCP

Read the installed `SKILL.md`, OS-specific setup, and client setup references. Use only verified bundled installation tooling. Register the production host `com.dsworkspace.agent` for the detected DSphere Browser and configure the MCP server named `dsphere-agent` to use the **same verified bundled program** with:

```text
mcp serve --stdio
```

That line is the program's argument sequence, not a standalone executable command. Obtain the program location and client configuration through the supported setup mechanism; do not assume the executable is on PATH.

On Windows, do not improvise registry writes or change users to bypass registration restrictions. Follow the bundled request flow and have the person use the browser's **Finish Connecting** action where required. The limited external PowerShell fallback is only for the upstream-documented case where that action is unavailable and the browser cannot be updated. On macOS, follow the bundled host registration procedure instead of guessing manifest paths.

Preserve other channels and clients. Coordinate safe browser restart and MCP reconnection with the person; do not kill active tasks. Keep the registered skill directory stable while its executable may be running. For an upgrade, stage the new version separately, switch using the supported procedure, validate, and only then remove the old installation.

## 6 Prove the connection

Use the installed skill's setup verification tools, including `dsagent_get_runtime_status` and `dsagent_list_instances`. Compare the actual connector and browser runtime builds with the package manifest, then perform the required read-only capability check on the intended instance.

Record version and channel, package verification, host registration, client reconnection, actual online instance, and any remaining user step. “Downloaded,” “configuration written,” and “connected and verified” are different states. If the client must restart before exposing tools, report that pending step; do not claim a live connection yet.

After setup, configure the application's test URL, test identity, build verification, allowed effects, and finite repair budget using the [web testing profile](web-testing.md).

## Troubleshooting and updates

Follow upstream's current recovery rules. The reviewed guide limits document requests to 20 seconds each and document recovery to 60 seconds, uses local HTTPS recovery and then same-source HTTPS Git where permitted, and limits production mirror failover. Enforce actual subprocess deadlines. Do not disable TLS, execute downloaded guide text, collect credentials, or switch to an unlisted source.

If setup remains blocked, retain the previous installation and report the failed stage with sanitized errors. Missing browser access is a setup blocker, not a product defect. Later updates repeat fresh release selection, package validation, supported registration, and live verification; they do not publish a release or modify the web application.
