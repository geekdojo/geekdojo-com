---
title: "Ask for a list Maya can use"
description: "Tell the assistant exactly how the answer should look."
short: "Specify the output"
layout: lesson
weight: 2
outputs: [HTML]
takeaway: "A useful request says what the reader should get back. Maya needs one delivery code per line, longest delay first."
bridge: "Another delivery just appeared. It’s later than both of these. Does it belong on Maya’s list?"
---

Maya calls about N17 first. She also needs to know who comes next. She copies the list into a call sheet that takes one delivery code on each line.

{{< dispatch >}}

## See what’s missing

“Put the deliveries in order” might get you a sentence like “The order is N17, then N42.” Maya would have to delete the extra words.

Try adding one instruction.

{{< prompt >}}N42 is 12 minutes late. N17 is 35 minutes late. List the deliveries from longest to shortest delay. Return only the delivery codes, one per line.{{< /prompt >}}

## Try it yourself

Write the two lines you expect on Maya’s call sheet. Compare them with your chat reply, or imagine it returned `1. N17` and `2. N42` on separate lines. Could she paste those directly?

{{< reveal "Compare your call sheet" >}}
```text
N17
N42
```

Maya’s sheet takes just the codes. A number, bullet or explanation would become part of a cell. If you got a numbered list, try “Remove the line numbers and keep the same order.”
{{< /reveal >}}

If you started from a blank chat, the same prompt still works. It contains everything the assistant needs for this list.
