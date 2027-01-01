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

<p class="moved-doc" id="dev-issue">Choose <a href="#dev-story"><code>dev-story</code></a> for a change or <a href="#dev-bug"><code>dev-bug</code></a> for a fix.</p>

## dev-story {#dev-story}

Use `dev-story` for one change a customer can see or use. Ask the agent to demonstrate the result with an example from the story. In the [Dispatch walkthrough](/developing-with-ai/first-product/#verify), Maya needs to see the most overdue delivery first. Check which delivery appears at the top of her list.

{{< usage "dev-story" >}}

## dev-bug {#dev-bug}

Use `dev-bug` when existing behavior breaks. If Maya switches depots and still sees the previous depot’s deliveries, ask the agent to reproduce that sequence on the affected build.

{{< usage "dev-bug" >}}

Look for a regression test that fails before the fix and passes afterward. If the failure is intermittent and the agent can’t reproduce it, agree on what evidence would show the fix worked.

## What stories and bugs share

1. **Claim the work.** If the work is available and the agent may implement it, the agent checks [dependencies and reservations](../scheduling/), claims the issue and moves it to **In progress**.
2. **Review the plan.** Check the proposed changes, exclusions and acceptance tests. The owner approves the plan unless an approved **Direct** plan already covers this work and the applicable rules allow it.
3. **Check the result.** The builder works in a separate working copy for each target. A [fresh reviewer](../review/#independent-review) checks the change.
4. **Confirm integration.** Each pull request links to the issue. The agent adds the return link once the [pull request is ready](../review/#ready-for-review). Check which revisions landed and which tests still need to run with other changes.

## dev-feature {#dev-feature}

Use `dev-feature` to manage related stories and bugs. Ask which issues can proceed in parallel and how the team will demonstrate the combined behavior.

{{< usage "dev-feature" >}}

The manager checks the approved child issues, reserves resources and starts a [`dev-story`](#dev-story) or [`dev-bug`](#dev-bug) session for each eligible issue. If your assistant can’t launch sessions, carry the manager’s brief into each new session and return its results. After integration, the manager groups related checks into a functional test of the feature.

### When a check fails

- **A story or bug fix fails its own test.** Return the evidence to the original builder for a fix and a rerun.
- **A later feature broke a story that passed.** Both managers agree who will fix it and which checks to repeat on the combined build. Reopening a closed issue requires the owner’s approval.
- **The defect is unrelated.** Record the failure, continue unaffected checks and use [`dev-bug-create`](../planning/#dev-bug-create) to draft a separate issue.
- **The expected behavior is unclear.** Show the owner what happened and ask for a decision before changing the requirement.

## dev-epic {#dev-epic}

Use `dev-epic` to coordinate feature managers when several features contribute to the same customer outcome.

{{< usage "dev-epic" >}}

The owner approves each feature start unless an approved **Direct** plan already covers it. The epic manager brings shared decisions to the owner, coordinates tests across features and checks that later changes preserve the behavior demonstrated earlier.

## Review the handoff

Look for the tested revisions, what passed, any remaining work and who owns the next decision. An integrated change can stay **Built** until the team demonstrates it. The owner decides what to accept and release.

When the manager reports that the work is ready, the owner can request [closeout](../closing/#closeout) once for the whole scope.
