---
title: "Find the first useful release"
description: "Order the features so dispatchers gain something even if development stops early."
short: "Sequence features"
layout: lesson
weight: 3
outputs: [HTML]
takeaway: "Save a view can ship by itself. Share a view waits for proof that a personal view survives signing out and back in."
bridge: "Sharing is next. Where should a decision go when it affects both teams?"
---

Today the dashboard remembers a starting depot. Maya still has to set up the filter and sort order after changing them during a shift.

Here’s the team’s proposed split for the handoff.

1. **Save a view.** Maya saves North, late deliveries and longest delay first under the name *Morning*. She can reopen those settings tomorrow.
2. **Share a view.** Maya offers *Morning* to Jo. Jo can give the copy a new name and choose her depot.

## Stop after one feature

Write down what each dispatcher can do if you ship only Save a view. Can you tell Jo the handoff is ready?

{{< reveal "Check the first release" >}}
Both can save personal views and reopen them. Maya can get her usual list back after changing the sort order. Jo still has to rebuild Maya’s settings correctly the first time. Keep the handoff open.
{{< /reveal >}}

With [`dev-epic-create`](/developing-with-ai/docs/planning/#dev-epic-create), you’d record that Share a view depends on Save a view. The same idea you practiced with stories now applies to whole features.
