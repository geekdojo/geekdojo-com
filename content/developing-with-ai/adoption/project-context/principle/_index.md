---
title: "Turn a rule into a check"
description: "Write a testing rule that a new teammate can apply to tomorrow’s deliveries."
short: "Write a principle"
layout: lesson
weight: 5
outputs: [HTML]
takeaway: "The decision defines what Dispatch should do. The engineering principle tells the team how to test a result a customer depends on."
bridge: "You know where to find the brief, decision and principle. Could a new session find all three without your help?"
---

Your **decision** says which deliveries belong on Maya’s list. An **engineering principle** tells the team how to check the work.

## Make the principle reusable

Today N17 is 35 minutes late. N42 is 12 minutes late. Imagine N42 falls 40 minutes behind tomorrow. Would your testing rule still work?

{{< choose "Which instruction belongs in the engineering principles?" "Always check that N17 comes first." "That remembers today’s answer. Tomorrow N42 could be the most overdue delivery." "Check the expected codes in order for the data you used." "Yes. The rule stays useful even when the data changes. You’ll still need an example to show a reviewer how it works." >}}

## Give the reviewer an example

Write one sentence for the whole team. Under it, show a reviewer how to check **today’s** North list. Keep the 12-minute delay for N42.

{{< reveal "Compare a principle and its application" >}}
**Principle.** When the order affects someone’s next action, test the exact items in the order that person receives them.

**Check for Dispatch.** Ask for Maya’s North list. Compare the entire result with these two lines.

```text
N17
N42
```

A reversed list, a missing code or a third line for South should all fail.
{{< /reveal >}}

Write your rule under **Principle**.
