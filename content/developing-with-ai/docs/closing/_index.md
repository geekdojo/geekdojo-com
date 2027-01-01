---
title: "Close out work"
short: "Closeout"
description: "Check for missing validation, follow up on regressions and find out which working copies can be removed."
layout: doc-topic
weight: 15
outputs: [HTML]
---

Development closeout checks that a result still holds across all affected repositories. The owner can request it for one issue, a feature or an entire epic. This guide explains when to ask, how far each check goes and who handles cleanup.

## Who can initiate closeout? {#closeout}

Only the owner can request closeout. When the combined checks pass, a manager may say “Ready to run `dev-feature-close #42` when you are.” Even at **Direct**, the manager waits. Asking “Are we ready?” produces a read-only report. It leaves every working copy in place.

After an explicit request, the [autonomy preset](../autonomy/) determines who normally performs eligible cleanup.

| Autonomy | Who writes the code? | Who performs cleanup? |
| --- | --- | --- |
| {{< autonomy 1 >}} | Human | Human |
| {{< autonomy 2 >}} | AI | AI |
| {{< autonomy 3 >}} | AI | AI |
| {{< autonomy 4 >}} | AI | AI |
| {{< autonomy 5 >}} | AI | AI |

At **Assist**, or whenever a rule reserves implementation for a human, the agent reports its findings and recommends cleanup steps. The human carries them out.

**Shipped** means a release reached users. **Accepted** records the owner’s decision about the result. The board’s [**Close** button](../board/#actions) requests development closeout. Closing the GitHub issue requires separate owner approval.

## dev-issue-close {#dev-issue-close}

For one story or bug, ask the agent to check the acceptance criteria against the integrated change, independent review and [test evidence](../review/#development-records).

{{< usage "dev-issue-close" >}}

For a bug, look for proof that the original failure no longer occurs. If the issue touched more than one repository, check that the report identifies the tested revision in each.

## dev-feature-close {#dev-feature-close}

Request this once for a feature. The manager checks every child issue, then verifies that the integrated result works for the customer.

{{< usage "dev-feature-close" >}}

Check which stories the combined test covered. If another feature must land before the team can finish validation, the manager identifies what’s missing and who can resolve it.

## dev-epic-close {#dev-epic-close}

Use this for a customer outcome that spans several features. The epic manager checks each feature and looks for interactions that could invalidate earlier results.

{{< usage "dev-epic-close" >}}

If later work broke an earlier story, the manager identifies the affected checks and preserves the work for a fix. Return the finding to [the responsible development team](../development/#when-a-check-fails). A closeout request alone doesn’t authorize repairs.

## What happens to the working copies?

A **worktree** is a separate working copy of a repository. During development, `dev-issue` can retire a reviewer’s or verifier’s temporary copy once the session has finished and saved its results. The builder’s copy stays available through validation.

At closeout, the manager checks every worktree in scope, including any copies left over from earlier reviews. Cleanup waits until the whole request passes. If any check remains unresolved, the manager keeps the work available and reports the next action.

Where cleanup is authorized, the agent removes only verified, clean copies that belong to the work and are no longer in use. Review the final report for what was removed, what was retained and why.
