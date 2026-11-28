# Automatic web testing and defect repair

English | [简体中文](../zh-CN/docs/web-testing.md)

This optional integration profile uses **dsphere-agent MCP and DSphere Browser** to test web applications after code changes. Once adopted in a web project's `AGENTS.md`, the loop is mandatory for changes affecting web behavior, including fixes discovered during testing. Adoption authorizes routine in-scope testing and local repairs in the declared test environment; it does not authorize unrelated features, production changes, publication, or third-party effects.

This is an instruction workflow executed by the coding agent during an active task. These Markdown files do not install a watcher, CI browser runner, or background repair service. The coding agent edits the application; dsphere-agent operates the browser and returns evidence.

Start with the [installation guide](dsphere-agent-installation.md). Use the current installed skill and supported MCP contracts for exact tool calls. This profile defines engineering requirements rather than freezing version-specific call schemas.

## W01 Configure the test boundary

Before the first run, record the approved application URL, build and start commands with working directories, application build identity check, test account or session, fixture data, allowed effects, cleanup procedure, and evidence location. Use a local or dedicated test environment by default. These are project-specific values, not values the agent may guess.

Define a finite repair budget. The starter policy is at most **three repair iterations per task**, each with explicit run timeouts; the project may choose a different finite budget before execution. Exhaustion means incomplete work with a handoff, not a passing gate. Browser retries and effect reconciliation have their own tighter limits from the installed skill.

Preserve existing authorization across repair iterations. Escalate only when the next action exceeds it or a material product decision is missing. Unrelated findings are recorded for their owner; they do not expand the patch automatically.

## W02 Trigger on every meaningful change batch

After each coherent code change affecting the web product, run focused automated checks and the build, then automatically run browser acceptance cases before declaring the change verified. Repeat after each repair and after integration changes that affect the result. Do not launch a separate browser run for every keystroke.

Derive cases from acceptance criteria and the changed dependency paths. Cover the affected user journey, invalid input, loading and empty states, permission behavior, persistence across refresh, and relevant cancellation, concurrency, or recovery. Include nearby flows that share the changed owner. For backend changes serving a web UI, verify the visible consumer as well as the service boundary.

Documentation-only changes may mark browser testing not applicable with a reason. A passing build alone never satisfies applicable browser acceptance.

## W03 Verify the environment and loaded application

Build and start or update the application using its documented procedure. Confirm the actual application revision through the project's build marker, manifest, or equivalent verifiable mechanism. If hot reload cannot prove freshness, rebuild and reload using the documented process.

Record dsphere-agent and DSphere Browser runtime identity separately from the application revision. Follow the installed skill to connect and select the intended browser when multiple instances exist. Missing browser, unsupported platform, unavailable MCP, wrong build, or absent test access blocks the browser gate. Do not silently substitute another browser tool and report DSphere verification.

Reserve shared runtimes and builds before mutation. Independent worktrees do not make shared browser execution or shared application environments safe for unrestricted parallel use. Follow the live capability's concurrency constraints.

## W04 Exercise the actual product

Supply the full test objective and planned steps through the skill's task mechanism. Open the approved application URL, observe controls, act through the supported dsphere-agent page tools, and verify the returned effects. Use current observed targets and revisions, not guessed handles or unobserved application routes.

Exercise the real interface, application owner, and persistence path. Do not manipulate the DOM, inject a fake response, or change stored data merely to make the test appear successful. Controlled fault injection belongs in a declared fixture or test environment and must be recorded.

Check the business outcome against the acceptance criterion: correct target, expected visible state, and persisted data when required. Reload or revisit through observed navigation to verify durability. An accepted tool call, click receipt, or success toast is not sufficient evidence by itself.

When a test needs collection of repeated records, use the skill's supported wizard and shared extraction owner. Do not assemble a separate observe-scroll-read collection loop. Reuse saved workflows only if their steps and inputs match the test; keep runtime outcomes distinct from workflow creation.

## W05 Review every run automatically

After success, failure, cancellation, partial completion, or an unknown outcome, inspect the same run's available page evidence, task receipts, application logs, errors, output artifacts, and relevant performance measurements. Collect logs only through permitted interfaces; unavailable console or server evidence remains a stated gap.

Record application revision, tool runtime versions, run and operation IDs, time window, reached stages, expected and actual outcomes, and sanitized evidence references. Separate product defects, test or fixture defects, environment failures, hypotheses, and evidence gaps. Use the [verification template](../templates/VERIFICATION.md).

## W06 Fix confirmed defects automatically

For a confirmed defect within the authorized task, continue without waiting for a separate request to fix it:

1. Establish failure evidence → root cause → broken invariant → correct owner. Compare equivalent entry points and adjacent recovery paths.
2. Record the finding with the [defect template](../templates/DEFECT.md). Repeated failure in the same area triggers a responsibility and duplicated-state review, not another local exception.
3. Add a new identifiable automated regression file. Reproduce the failure before fixing it when safe; otherwise explain the evidence and limitation. Add integration coverage for the real failed boundary.
4. Correct the shared application or domain owner and necessary adapters. Preserve contracts and unrelated changes. Never weaken the test or success criterion to pass.
5. Run the new regression and affected checks, rebuild and reload the application, confirm its new revision, and repeat the original browser case plus impacted neighboring cases.

A test or fixture defect is corrected only with independent evidence that its expectation or setup was wrong. Do not automatically classify every browser failure as a product bug. A browser integration failure does not authorize modifications to a separate tool's source repository.

## W07 Handle stop conditions truthfully

Stop new effects on cancellation, denied permission, destructive uncertainty, or an unresolved outcome. After timeout or interruption, reconcile read-only before replaying any effect. A login wall pauses the run for the supported user handoff; it is neither a product defect nor a passed test. Resume from current evidence after access is restored.

Missing dependencies, unavailable tools, exhausted budgets, unresolved product choices, or persistent unexplained failures require a bounded handoff with evidence and the next action. Do not continue endless repair attempts or claim completion. Preserve the failed case and any saved results.

Resolve active runs and questions before finishing the browser task. Close only task-owned pages and release reserved resources after preserving permitted evidence; keep pages explicitly requested by the user.

## W08 Enforce the completion gate

G3 requires the new regressions and affected automated checks to pass. G4 additionally requires the original failing browser case and impacted acceptance cases to pass against the final loaded application build. G5 rechecks impacted behavior after integration. A skipped or blocked required case keeps the applicable gate unresolved unless an authorized exception is recorded.

Report each discovered defect, its cause and owner, changed files, new regression, exact test commands and results, final application revision, browser evidence, and remaining limits. Passing means the declared acceptance scope passed; it does not prove the entire product is defect-free.

```text
code change → focused checks and build → confirm loaded application
     → DSphere browser acceptance → review evidence
         → confirmed in-scope defect → regression + owner fix → rebuild → retest
         → all required cases pass → review and completion gates
         → blocked / canceled / budget exhausted → honest handoff
```

## Adoption prompt

> After each meaningful web application code change, use the installed dsphere-agent skill and DSphere Browser to run the affected acceptance cases on the approved test URL. Verify the loaded application build. Review every run and automatically fix confirmed defects within the task scope at the correct owner, adding a new regression file and boundary coverage. Rebuild and repeat the failed and impacted cases. Use the configured finite repair budget. Stop for unresolved effects, missing authority, product ambiguity, or unavailable prerequisites; report evidence and blockers. Do not change production data, publish, or claim an unexecuted test passed.
