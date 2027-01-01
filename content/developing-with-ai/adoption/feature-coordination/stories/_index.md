---
title: "Give each story a test"
description: "Split Maya’s dashboard into pieces you can demonstrate one at a time."
short: "Split the stories"
layout: lesson
weight: 2
outputs: [HTML]
takeaway: "Keep three stories for the dashboard. Show the list, choose a depot and remember the choice."
bridge: "Can three agents start those stories right now?"
---

Maya wants North’s late deliveries waiting for her when she signs in. A builder suggests three stories called *screen*, *database* and *tests*.

Try demonstrating “database” to Maya. What could she do to tell you whether it works?

## Start with one action

Here’s how I’d write the first story.

> **List.** Given North as the current depot, show its late deliveries on the dashboard. Use the same rule as the command. In our sample I should see N17 before N42 and no S03.

A builder can supply North in a test while someone else works on how Maya picks it. That gives us a way to check one piece before we put the whole dashboard together.

## Try it yourself

Write a short demonstration for each remaining story. Stop the first one before anyone signs out.

1. **Choose.** How could you tell the current depot changed?
2. **Remember.** How could you prove a choice lasted beyond this visit?

{{< reveal "Compare the two demonstrations" >}}
**Choose.** Use a test account allowed to cover both depots. Switch from North to South. The dashboard’s current depot now says South. A dispatcher with access to North alone can only choose North.

**Remember.** Start at South. Save North as the starting depot. Sign out and back in. The dashboard should open at North.

The list and the depot control still have to work together. Save that demonstration for the whole feature.
{{< /reveal >}}
