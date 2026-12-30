---
title: "Catch a missing rule"
description: "Find the piece of information an assistant needs before it can choose the right deliveries."
short: "Catch an assumption"
layout: lesson
weight: 3
outputs: [HTML]
takeaway: "Choose the depot first. Then put its late deliveries in order. Keep both parts of that rule."
bridge: "A reply can look tidy and still be wrong. How would you catch that before Maya picks up the phone?"
---

Maya still needs one delivery code per line. Dispatch now sends her a list from two depots. A *depot* is the local office responsible for a group of drivers.

{{< dispatch "south" >}}

## See the problem

Try this updated request in your chat, or read it and predict the first code.

{{< prompt >}}N42 at North is 12 minutes late. N17 at North is 35 minutes late. S03 at South is 60 minutes late. List the deliveries from longest to shortest delay. Return only the codes, one per line.{{< /prompt >}}

That puts S03 at the top. At 60 minutes late, it’s the obvious first choice. But **Maya works at North**. Someone at South handles S03.

The assistant knew the delays. We never told it which office Maya covers.

## Try it yourself

Choose the instruction you’d add to the request.

{{< choose "Which rule would work again tomorrow?" "Leave out S03" "That fixes today’s list. A different South delivery could slip through tomorrow. Tell the assistant which depot Maya covers." "Include only North deliveries" "Yes. The rule still works if every delivery code changes tomorrow. Of the two North deliveries, N17 has the longer delay." >}}

Add the rule to the request above and try it again. If you’re working here, write down the two codes you expect before you check.

{{< reveal "Compare prompts and results" >}}
“Maya handles only North. N42 at North is 12 minutes late. N17 at North is 35 minutes late. S03 at South is 60 minutes late. List only Maya’s deliveries, longest delay first. Give just the codes, one per line.”

The result should be N17, then N42 on the next line. The later delivery at South stays with South.
{{< /reveal >}}
