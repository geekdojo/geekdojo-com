---
title: "Check the answer before using it"
description: "Make an answer key from the original facts, then use it to spot a plausible mistake."
short: "Check the answer"
layout: lesson
weight: 4
outputs: [HTML]
takeaway: "Keep a small example with an answer you worked out yourself. You can reuse it whenever the instructions change."
bridge: "You can now judge a reply. What happens if you close the conversation that taught the assistant the rules?"
---

Maya handles **North only**. She wants one code per line, longest delay first. Use the same morning list.

{{< dispatch "south" >}}

## Make an answer key

I start by crossing out South’s row. I’m left with N42 and N17. Then I compare the minutes. N17 is 35 minutes late, so it comes before N42 at 12 minutes.

That gives me a way to check an answer even if the assistant sounds completely confident.

## Try it yourself

Suppose an assistant returns this list.

```text
N42
N17
```

{{< choose "What should Maya do?" "Use it. Both North deliveries are here." "Counting the deliveries would pass this answer. Compare the first code with the longest North delay. The order is reversed." "Send it back. The first call is wrong." "Right. The list has both North deliveries, but 12 minutes comes before 35. Ask for the longest delay first." >}}

Write a correction that tells the assistant which rule it missed. Then decide whether the following reply is ready to paste.

```text
N17
S03
```

{{< reveal "Check the second reply" >}}
The first line is right this time. The second line belongs to South, and N42 is missing. Compare **both lines in order** with your answer key.

```text
N17
N42
```
{{< /reveal >}}
