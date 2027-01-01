---
title: "Would you approve this plan?"
description: "Ask how the agent will prove that Maya gets the right first call. Catch a weak test while the plan is still easy to change."
layout: lesson
short: "Review the plan"
weight: 4
outputs: [HTML]
takeaway: "Ask how the agent will check what the person using the change actually sees."
bridge: "You’ve agreed on the result. How will you know whether the test can actually fail?"
---

You have a story. Now you get to ask **“How are you going to build this?”**

Here’s a sample plan from an agent using [`dev-story`](/developing-with-ai/docs/development/#dev-story).

## Review the proposed plan

> I’ll add a command in Dispatch that lists late deliveries for the selected depot. I’ll test the part of the code that sorts the deliveries. Once that works, we’re done.

{{< choose "Would you approve this test plan?" "Yes, sorting is the hard part." "Suppose the program sorts correctly, then prints nothing. This test would pass and Maya would still be waiting for her list." "Ask the agent to run Maya’s command too." "Exactly. Test what Maya types and what appears on her screen. Ask for the two North lines in order, and no other codes." >}}

Write one sentence to improve the plan.

{{< reveal "Compare a stronger plan" >}}
“I’ll run the command Maya will use. For North, I’ll check the whole result against N17 then N42, one code per line.”

In an earlier Dispatch trial, the [reviewer](/developing-with-ai/adoption/independent-review/review/) had this same requirement. Here are the plan’s exact words for the expected output.

> After the change it prints `N17`, then `N42`, and nothing else.
{{< /reveal >}}
