---
title: "Would you accept the result?"
description: "Compare the agent’s answer with the story in Maya’s words."
layout: lesson
short: "Accept the result"
weight: 6
outputs: [HTML]
takeaway: "You can take one request from a story to a result you’ve checked yourself. You decide whether that result meets the promise."
bridge: "N17 really does come first today. How much did those passing tests prove about tomorrow?"
---

The agent says the story is done. Read Maya’s request once more.

> When I start my shift, I want the late deliveries at North in call order.

The practice list has three late deliveries. North’s N09 has already arrived, so it’s off the list.

{{< dispatch "south" >}}

## Decide whether to accept

Imagine Maya types `python3 late.py North` and sees this.

```text
N17
N42
```

Would you accept the result for this example? Explain the order and the two omissions.

{{< reveal "Compare your decision" >}}
Yes. N17 is 35 minutes late and N42 is 12 minutes late. S03 belongs to South. N09 already arrived.

You’ve checked one example. You still don’t know how the command would handle a different morning.
{{< /reveal >}}
