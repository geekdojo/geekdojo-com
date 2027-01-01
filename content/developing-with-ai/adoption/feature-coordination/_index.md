---
title: "Give Maya a dashboard"
description: "Define one result that several agents can work toward together."
layout: lesson
unit: "Feature-driven development"
outcome: "Decide which stories can start together and test the whole feature."
short: "Define a feature"
weight: 5
outputs: [HTML]
takeaway: "Maya can sign in tomorrow and make the right first call. That’s the result the whole team owes you."
bridge: "How many parts of that promise could you check separately?"
---

Maya at North likes the example call list. She asks a new question.

> Can I see my calls when I sign in tomorrow?

Imagine Maya already has a dashboard showing current deliveries. We’ll use it to practice directing a team.

## Decide what to ask for

A *feature* is something useful a customer can do. It might take several stories to get there. Here’s a first draft for [`dev-feature-create`](/developing-with-ai/docs/planning/#dev-feature-create).

> Put the late deliveries on the dashboard.

Use Maya’s morning list to find a way that draft could pass while Maya still calls the wrong driver.

{{< dispatch "south" >}}

{{< reveal "Check the draft against Maya’s shift" >}}
A dashboard showing every late delivery, longest delay first, puts S03 at the top. That’s South’s call. Even if Maya chose North yesterday, the draft says nothing about what she’ll see today.
{{< /reveal >}}

Rewrite the request so a team can tell when it’s done.

{{< reveal "Compare feature requests" >}}
“Let Maya choose North as her starting depot. When she signs back in, show North’s late deliveries, longest delay first.”

With our example, Maya should see N17 then N42 and no S03.
{{< /reveal >}}

[Learn more about how GitHub connects features and stories](/developing-with-ai/docs/workflow/#hierarchy)
