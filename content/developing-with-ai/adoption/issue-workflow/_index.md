---
title: "Give an agent one job"
description: "Separate an existing rule from a request for new work."
layout: lesson
unit: "Story-driven development"
outcome: "Describe a small change and decide whether an agent delivered it."
short: "Identify the change"
weight: 3
outputs: [HTML]
takeaway: "The brain explains the rule. A story says what needs to change. The application is where the change would happen."
bridge: "How would Maya describe the change in her own words?"
---

An *agent* is an AI assistant that can take actions, like writing code or running a test. To give one a job, separate what it should remember from what you’re asking it to change.

Maya sorts late deliveries for North, longest delay first. She’s tired of asking for the same list in chat. She wants to type one command instead.

## Give each sentence a home

1. Each depot calls its own drivers.
2. Let Maya type a command to see her list.

{{< choose "Which sentence describes the work?" "The first sentence" "That’s a rule to keep in the brain. It applies every time Maya uses the list." "The second sentence" "Exactly. Maya can’t do that today. You could tell when the work was done by watching her try it." >}}

In AI OS, the rule lives in the **brain**. The request goes in a **story**, tracked as a GitHub issue. An agent would make the change in the **application**. For this lesson, just write down the request.

[Learn more about where stories live in GitHub](/developing-with-ai/docs/workflow/#where-work-lives)
