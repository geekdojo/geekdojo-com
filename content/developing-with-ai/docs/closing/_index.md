---
title: "Close out work"
short: "Closeout"
description: "Check for missing validation, follow up on regressions and find out which working copies can be removed."
layout: doc-topic
weight: 15
outputs: [HTML]
---

Development closeout checks that a result still holds across all affected repositories. The owner can request it for a story, bug, feature or entire epic. This guide explains when to ask, how far each check goes and who handles cleanup.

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

<p class="moved-doc" id="dev-issue-close">Choose <a href="#dev-story-close"><code>dev-story-close</code></a> for a story or <a href="#dev-bug-close"><code>dev-bug-close</code></a> for a bug.</p>

## dev-story-close {#dev-story-close}

Ask the agent to match each acceptance case to [test evidence](../review/#development-records) for the integrated story. Check that the independent review covers the revision that landed.

{{< usage "dev-story-close" >}}

If a feature test covered the story, ask which part of that test demonstrated the result the customer needed.

## dev-bug-close {#dev-bug-close}

Ask the agent to check the original reproduction steps and the regression test against the integrated fix. For intermittent failures, review the evidence you agreed on during [development](../development/#dev-bug).

{{< usage "dev-bug-close" >}}

Check that the report identifies the tested revision in each affected repository and shows that the original failure no longer occurs.

## dev-feature-close {#dev-feature-close}

Request this once for a feature. The manager checks every child issue, then verifies that the integrated result works for the customer.

{{< usage "dev-feature-close" >}}

Check which stories and fixes the combined test covered. If another feature must land before the team can finish validation, the manager identifies what’s missing and who can resolve it.

## dev-epic-close {#dev-epic-close}

Use this for a customer outcome that spans several features. The epic manager checks each feature and looks for interactions that could invalidate earlier results.

{{< usage "dev-epic-close" >}}

If later work broke an earlier story, the manager identifies the affected checks and preserves the work for a fix. Return the finding to [the responsible development team](../development/#when-a-check-fails). A closeout request alone doesn’t authorize repairs.

## What happens to the working copies?

A **worktree** is a separate working copy of a repository. During development, either `dev-story` or `dev-bug` can retire a reviewer’s or verifier’s temporary copy once the session has finished and saved its results. The builder’s copy stays available through validation.

At closeout, the manager checks every worktree in scope, including any copies left over from earlier reviews. Cleanup waits until the whole request passes. If any check remains unresolved, the manager keeps the work available and reports the next action.

Where cleanup is authorized, the agent removes only verified, clean copies that belong to the work and are no longer in use. Review the final report for what was removed, what was retained and why.
