---
title: "Hand over a whole issue"
short: "One issue"
description: "Review a proposed bug fix. Can a dispatcher keep an existing view and still save a new one?"
layout: lesson
weight: 3
outputs: [HTML]
human: "You decide which behavior belongs in the fix, approve the plan and review the change before merging."
agents: "A builder reproduces the problem and implements the approved plan, then a fresh agent checks the work."
---

Tired of explaining how to reproduce a bug and when to stop for review? A *skill* gives each new session the same instructions for a recurring job. Geekdojo used one to set up hardware. In Geekdojo AI OS, `dev-issue` guides a coding agent through a single change.

## Review the proposed plan

In this fictional delivery dashboard, Maya shares her *Late deliveries* view for North depot. Jo has a view of the same name for South. The copy dialog offers two buttons, **Save** and **Cancel**. Clicking Save replaces Jo’s view with Maya’s.

You’re the product owner. Would you approve this plan?

> **Plan 1**
>
> When the name is taken, disable Save and tell Jo the name is in use. Test that Jo’s original view is still there and that a first-time recipient can save a copy.

Picture Jo at the disabled button. The plan protects the old view. Jo’s only remaining option is Cancel.

If you came straight here, you can [try the original customer request](/developing-with-ai/adoption/first-prompt/) or [read the decision behind independent copies](/developing-with-ai/adoption/project-context/).

## Give the builder a boundary

Ask for another plan. Keep the fix inside the copy dialog and its save operation. Leave sharing permissions and the main dashboard alone.

> **Plan 2**
>
> On a duplicate, keep the dialog open with an editable name. Save only if the name is still free at the instant the copy is created. Cancel closes the dialog without changing either account.
>
> 1. Start with Jo’s existing South view. Try Maya’s North view under the same name. Reopen Jo’s original and check it still shows South. Today this fails.
> 2. Try again, then cancel. Neither account should gain or lose a view.
> 3. Use the dashboard to save as *North cover*. Reopen both of Jo’s views and Maya’s original. Check each depot.
> 4. Try a name that was free from the start. Jo should still be able to save in one step.

Ask how to recover if the fix fails. Reverting to the old version would bring back the overwrite bug. Keep copying disabled during recovery. Decide separately how to help customers who already lost views.

You can now approve Plan 2 with that recovery step. When the builder reports back, look for the failed check on the original version and the same check passing after the fix. Have a fresh agent challenge the work before you review it.

## Optional practice for builders

Try [your first product](/developing-with-ai/first-product/) or use `create-story` to draft a small request with invented test data. After you approve the issue and check its destination, give its URL to `dev-issue`. It assigns the issue to you and moves it to In progress. The plan says how much review the change needs. The builder waits for **your explicit approval of that version** before editing. A change in risk or scope comes back to you.

After approval, follow the failing case through the fix and project tests. Independent review is part of this same skill. It stops after three rounds and brings you whatever still blocks. If your tool can’t start a fresh session, carry the [review brief](/developing-with-ai/docs/#verification) to one and keep review pending until it reports. Review the changes yourself before deciding whether to merge.

## Repeat it on another issue

Give a colleague the handoff with the revisions, steps, results and remaining gaps. Can they reproduce the result without your conversation? Try a second issue and put any missing recurring instructions where a new session can find them.

One detail in Plan 2 still needs a test. If a second window saves the name while Jo is typing, will the check catch it? [Challenge the evidence](/developing-with-ai/adoption/independent-review/) before relying on a pass.
