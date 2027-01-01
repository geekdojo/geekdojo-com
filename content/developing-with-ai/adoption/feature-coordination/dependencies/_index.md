---
title: "Find the real blocker"
description: "Tell which story needs another one to finish before it can start."
short: "Map dependencies"
layout: lesson
weight: 3
outputs: [HTML]
takeaway: "Remember needs Choose. List and Choose can start together."
bridge: "You’ve found two possible starts. Now check whether the team can actually run both."
---

Dispatch has grown. The team now keeps the delivery service in one repository and the dashboard in another. Both belong to the same product and share [one GitHub Project](/developing-with-ai/docs/projects/).

The List builder works on the delivery service. The Choose builder works on the dashboard. They agree on how the dashboard tells the service which depot to use. Each can supply a sample depot in a test. The Remember builder needs to add a control to the finished depot picker.

## Draw one arrow

Write **List**, **Choose** and **Remember** on paper. Draw an arrow from the story that needs to finish first to the one that has to wait. Which story can you leave on its own?

{{< reveal "Check your arrow" >}}
**Choose → Remember** means “finish Choose before starting Remember.” This is a *dependency*. List can use a sample depot, so it needs no arrow.
{{< /reveal >}}
In AI OS, [`dev-feature-create`](/developing-with-ai/docs/planning/#dev-feature-create) maps the dependency. When you approve the stories, [`dev-story-create`](/developing-with-ai/docs/planning/#dev-story-create) links them in GitHub so Remember shows **Blocked by** Choose.

## Try it yourself

A second agent is available. Could they work on List while the first agent builds Choose?

{{< choose "Can List start?" "Yes, use a sample depot." "Right. List can show the calls for North without a working picker." "No, everything needs the picker." "Remember needs a working picker. List just needs to know which depot to show. You can give it a sample." >}}
