---
title: "What did the test actually check?"
description: "Read a passing result and say exactly what it proves about Maya’s first call."
unit: "Building trust"
outcome: "Challenge a passing test and decide which approvals to keep."
short: "Read a passing test"
layout: lesson
weight: 4
outputs: [HTML]
takeaway: "A passing check only answers the question the test asked. Ask to see what it compared."
bridge: "You know which test you prefer. Can you prove it would catch a mistake?"
---

An agent reports that Maya’s call list passed its test. You expect N17 first because it’s 35 minutes late. N42 is only 12 minutes late.

## Read past the word “passed”

Suppose someone simplifies the check. Here’s the report.

> North call list · Passed
>
> Expected two lines. Got two lines.

Here’s the output from that run.

```text
N42
N17
```

{{< choose "Can Maya trust the first line?" "No. The test only counted lines." "Exactly. Two lines are present, but Maya would call about the shorter delay first." "Yes. The North test passed." "Read the comparison. Any two lines would pass, even two copies of N42. Maya needs the longest delay first." >}}

## Ask for a stronger check

Write down the smallest change to the test that would catch this mistake. Keep the command as it is.

{{< reveal "Compare your test with mine" >}}
I’d compare the complete list, in order, with these two lines.

```text
N17
N42
```

A check for both codes in any order would still pass the bad result. The order is the reason Maya uses Dispatch.
{{< /reveal >}}

<p class="moved-lesson" id="check-the-view-jo-would-lose">The saved dashboard example moved to <a href="/developing-with-ai/adoption/epic-planning/teams/#check-the-view-jo-would-lose">the two-window test in Unit 6</a>.</p>
