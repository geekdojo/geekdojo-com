---
title: "Show the agent what success looks like"
description: "Give a story one example with a clear expected result."
layout: lesson
short: "Define success"
weight: 3
outputs: [HTML]
takeaway: "An acceptance case connects the data, what Maya does and what she should see."
bridge: "The story says what should happen. How will the agent prove it?"
---

An *acceptance case* gives a starting point, an action and the result you’ll accept. Start with Maya’s familiar morning.

{{< dispatch "south" >}}

Now add one North delivery, **N09**. It was 50 minutes late, but the driver has already delivered it. Maya doesn’t need to call.

## Predict the result

Imagine Maya types `python3 late.py North`. That’s the command for her depot. Write the lines you’d expect on her screen.

{{< reveal "Check your answer" >}}
```text
N17
N42
```

S03 belongs to South. N09 is finished. That leaves the two active North deliveries, 35 minutes late and 12 minutes late, in that order.
{{< /reveal >}}

Add your two expected lines to the story. Someone else should now be able to tell whether the change worked.
