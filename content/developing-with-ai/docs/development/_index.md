---
title: "Direct the work"
short: "Development"
description: "Start a story or bug fix, coordinate a feature or manage an epic with several teams."
layout: doc-topic
weight: 13
outputs: [HTML]
---

Development begins with a [filed GitHub issue](../planning/#verify). The skill you choose determines which work the agent coordinates and how it checks the result. Use this guide to start at the right level, understand the points where you’ll need to make a decision and handle a failed check.

## Before you start

Open the team’s AI OS folder. Supply the product name and the issue URL. You can also use a shorter reference when you know the issue repository.

- `#12` refers to the active product’s default issue repository.
- `dashboard#12` selects a registered repository named `dashboard`.
- `OWNER/REPO#12` distinguishes repositories with the same name under different owners.

The agent checks the issue, then confirms each repository the work will change against the product brief. If the reference is ambiguous or a repository is unregistered, [resolve the mismatch](../troubleshooting/#wrong-application) before continuing.

Check the [autonomy settings](../autonomy/) and exceptions for each target. At **Assist**, or when a human owns implementation, the agent offers advice and leaves the issue unclaimed. At **Implement**, the agent writes and tests the code. The owner reviews the changes before commit, authorizes any push or pull request and integrates the change.

## dev-issue {#dev-issue}

Use `dev-issue` for a single story or bug. Ask the agent to explain the intended outcome and where it needs your approval.

{{< usage "dev-issue" >}}

1. **Claim the work.** If the work is available and the agent may implement it, the agent checks [dependencies and reservations](../scheduling/), claims the issue and moves it to **In progress**.
2. **Review the plan.** Check the proposed changes, exclusions and acceptance tests. The owner approves the plan unless an approved **Direct** plan already covers this work and the applicable rules allow it.
3. **Check the result.** The builder works in a separate working copy for each target. For a bug fix, look for a test that reproduced the problem before the fix and passed afterward. A [fresh reviewer](../review/#independent-review) checks the change.
4. **Confirm integration.** Each pull request links to the issue. The agent adds the return link once the [pull request is ready](../review/#ready-for-review). Check which revisions landed and which tests still need to run with other changes.

## dev-feature {#dev-feature}

Use `dev-feature` to manage related stories and bugs. Ask which issues can proceed in parallel and how the team will demonstrate the combined behavior.

{{< usage "dev-feature" >}}

The manager checks the approved child issues, reserves resources and starts separate `dev-issue` sessions for eligible work. If your assistant can’t launch sessions, carry the manager’s brief into each new session and return its results. After integration, the manager groups related checks into a functional test of the feature.

### When a check fails

- **A story fails its own test.** Return the evidence to the original builder for a fix and a rerun.
- **A later feature broke a story that passed.** Both managers agree who will fix it and which checks to repeat on the combined build. Reopening a closed issue requires the owner’s approval.
- **The defect is unrelated.** Record the failure, continue unaffected checks and use [`create-bug`](../planning/#create-bug) to draft a separate issue.
- **The expected behavior is unclear.** Show the owner what happened and ask for a decision before changing the requirement.

## dev-epic {#dev-epic}

Use `dev-epic` to coordinate feature managers when several features contribute to the same customer outcome.

{{< usage "dev-epic" >}}

The owner approves each feature start unless an approved **Direct** plan already covers it. The epic manager brings shared decisions to the owner, coordinates tests across features and checks that later changes preserve the behavior demonstrated earlier.

## Review the handoff

Look for the tested revisions, what passed, any remaining work and who owns the next decision. An integrated change can stay **Built** until the team demonstrates it. The owner decides what to accept and release.

When the manager reports that the work is ready, the owner can request [closeout](../closing/#closeout) once for the whole scope.
