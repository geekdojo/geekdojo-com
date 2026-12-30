---
title: "Start two stories together"
description: "Choose what starts next when an agent finishes early."
short: "Run stories together"
layout: lesson
weight: 4
outputs: [HTML]
takeaway: "A story needs both a free agent and its prerequisites."
bridge: "Choose is finished. What should the dashboard remember about that choice?"
---

You have two agents. List and Choose can each start. Remember needs the finished picker from Choose.

A feature manager like [`dev-feature`](/developing-with-ai/docs/development/#dev-feature) coordinates the agents. Give it one instruction.

> Start List and Choose together. Hold Remember until Choose is ready.

## A slot opens up

The List agent finishes first. Choose is still in progress. What should the manager do?

{{< choose "Can Remember start now?" "Yes, an agent is free" "The team has capacity, but the picker is still missing. A free agent can’t remove that dependency." "Wait for Choose" "Right. Once Choose is finished and checked, the manager can start Remember." >}}

Now switch the order. If Choose finishes first and passes its checks, Remember can start while List continues.
