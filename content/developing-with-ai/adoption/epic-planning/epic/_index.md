---
title: "Define the handoff"
description: "Give the team a goal that covers both dispatchers and leaves room to question the plan."
short: "Define an epic"
layout: lesson
weight: 2
outputs: [HTML]
takeaway: "Jo gets an independent copy of the settings. Each dispatcher sees current deliveries for a depot they can access."
bridge: "If the team had to stop after its first feature, what would anyone be able to use?"
---

Jo missed the sort order when she rebuilt Maya’s dashboard from a screenshot. You promised to look at sharing settings.

An *epic* groups several features around one customer outcome. In Dispatch, Maya needs a way to save her settings and Jo needs a way to reuse them.

## Interview the owner

Here’s a request for [`dev-epic-create`](/developing-with-ai/docs/planning/#dev-epic-create).

> Jo should be able to start a South shift with Maya’s late deliveries filter and sort order. Ask me about the handoff before drafting the epic. Wait before filing anything.

An agent asks, “Tomorrow Maya switches her screen to show the shortest delay first. Should Jo’s screen change too?”

## Try it yourself

Jo says she needs to keep control of her own calls. Which design gives Jo control over her own call order?

{{< choose "Which design would you approve?" "A live link that follows Maya’s settings" "That would let Maya change Jo’s call order in the middle of a shift. Jo asked to keep control." "A copy that Jo can change independently" "Yes. Jo can keep the longer delays first even while Maya tries a different order." >}}

{{< reveal "Compare the outcome you’d give the team" >}}
> Jo copies the filter and sort order into her own view and chooses South. Each dispatcher keeps their own permissions. Changes to Maya’s settings leave Jo’s copy alone. When a driver finishes a delivery, it drops off the list the next time Jo opens it.

A *view* is a set of dashboard settings. Jo keeps the settings while the delivery data changes.
{{< /reveal >}}
