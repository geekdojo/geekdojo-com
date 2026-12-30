---
title: "Why does Jo want Maya’s dashboard?"
description: "Ask a customer to show you what went wrong before you give several teams a job."
layout: lesson
unit: "Epic-driven development"
outcome: "Choose a customer problem, direct several features and decide what can ship."
short: "Understand the request"
weight: 6
outputs: [HTML]
takeaway: "Jo wants to reuse Maya’s way of choosing the first call. The deliveries and the permissions still belong to each depot."
bridge: "How would you turn that handoff into a goal several teams can work toward?"
---

Maya starts at North each morning. She sees late deliveries first, longest delay at the top. Jo handles South.

> Could I have a copy of Maya’s dashboard?

You’re leading the team. Before deciding what to build, find out what Jo means.

## Ask about the last shift

I’d start with “Show me how you got ready for work yesterday.”

{{< reveal "Hear Jo’s answer" >}}
“Maya sent a screenshot. I picked South and filtered the list to late deliveries like she did. I clicked the minutes column once. That put the shortest delay first. I’d already called the driver before I noticed.”
{{< /reveal >}}

## Try it yourself

Should Jo get Maya’s list of deliveries or the way Maya sorts them?

{{< dispatch "south" >}}

{{< choose "Which driver should Jo call first?" "S03, the longest delay at South" "Yes. Jo needs Maya’s filter and sort order applied to South’s current deliveries." "N17, the first delivery on Maya’s list" "N17 belongs to North. A perfect copy of Maya’s list could still send Jo to the wrong driver." >}}

[Learn more about who manages the work across an epic](/developing-with-ai/docs/workflow/#responsibilities)
