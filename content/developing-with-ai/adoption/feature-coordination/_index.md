---
title: "Run a feature across several sessions"
short: "Coordinate issues"
description: "Choose which issues can start together, pause one for a decision and pick up the whole feature from the handoff."
layout: lesson
weight: 5
outputs: [HTML]
human: "You set the feature boundary, approve each issue plan and try the combined result."
agents: "A feature manager reserves work for separate issue sessions and checks what has been integrated."
---

In October, we opened and named 18 issue sessions by hand for one Geekdojo feature. Another session coordinated tests on the hardware. Someone still had to work out which session could go next.

In Geekdojo AI OS, you give that job to a managing session running `dev-feature`. Go back to the start of the dashboard fix. This time you’re coordinating the whole feature, including the help page and the tests other agents will need to run.

## Pick two issues to start

Your fictional dashboard team wants Jo to be able to copy Maya’s saved view without losing existing settings. You have room for two issue sessions. Work down this list in order.

| Issue | Work | What it needs |
| --- | --- | --- |
| save | Protect an existing view when names clash | Exclusive use of Jo’s test account |
| help | Explain independent copies in the help page | A local preview of the help page |
| reopen | Check both views after signing in again | The integrated save fix and separate test accounts |
| cancel | Test closing the current dialog without saving | Jo’s test account |

Assume each issue touches different files. Write down your choices and why each remaining issue has to wait. Here’s what the scheduler reports for that queue.

```text
START save
START help
WAIT reopen (needs save)
WAIT cancel (save reserves account:jo)
```

A second account could let the cancel test run as soon as there’s room. The reopen test would still need a working fix.

## Leave one decision open

The save builder asks whether Jo may replace an existing view after a warning. While you consider that, the help session can continue explaining whose settings change when a copy is edited.

Suppose the help change has now been reviewed, merged and verified. Is there room to start the cancel test?

There’s a spare slot. The save session still owns the account while it waits for you. Starting the cancel test could erase the setup needed to reproduce the bug. After closing the managing chat, you should be able to recover this handoff.

> The save builder holds the save code and Jo’s account pending a product decision on replacement. The updated help page is in the main branch. The reopen test needs proof of the save fix on that branch. The cancel test needs Jo’s account released.

Require an unused name. Review the updated plan. Even after its tests pass, keep *reopen* waiting until the manager confirms the merge and required checks. Once the manager releases Jo’s account, both remaining sessions can start from the updated code.

## Optional practice for builders

In [your AI OS checkout](/developing-with-ai/start/), use `create-feature` to draft one small capability. Once you have approved the feature and its stories, give the feature URL to `dev-feature`. Compare your predictions with the [scheduler](/developing-with-ai/docs/#scheduling). Its output is a recommendation. The manager records each reservation before dispatching an authorized `dev-issue` session with a separate working copy. That session claims its story on the board. Carry the individual briefs to fresh sessions yourself if your assistant can’t launch them.

Pause for one decision and restart the manager from the tracker and evidence. Tell the new session to resume the feature, or it stops because the feature is already taken. Check that it can name each owner and explain exactly what would unblock each wait.

## Try the feature after the pieces come together

Have Jo cancel once, then save under a new name and sign in again. Check both of Jo’s views and Maya’s original. Try the previous workflow with copying disabled, too. You decide whether to accept the feature.

Now imagine two other features need the same accounts and your attention. [Bring those decisions into one session](/developing-with-ai/adoption/epic-planning/).
