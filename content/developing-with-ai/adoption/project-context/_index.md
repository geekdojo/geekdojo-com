---
title: "Give a new session the reason behind a decision"
short: "Project context"
description: "Save one product decision where a new agent can find it. Then open a fresh conversation and see which question comes back."
layout: lesson
weight: 2
outputs: [HTML]
human: "You settle the open question and decide when to revisit earlier choices."
agents: "A new agent traces a requirement to its source and flags what the record leaves open."
---

You explain on Monday why a teammate’s edits must never change your dashboard. On Tuesday a different coding agent proposes letting the entire team edit one saved view. Where could it have found Monday’s decision?

In May, Geekdojo began collecting design notes for Rasputin, its homelab cluster project. Those documents became the model for the **project brain** in Geekdojo AI OS. A short index points agents to the files that explain your decisions.

## Sort out two conflicting notes

In this fictional project, Maya’s dashboard shows late deliveries for North depot. Jo wants to use the same settings at South. Imagine a new session has found these records.

- An early design note says everyone on a shift edits the same view. It’s marked *superseded* and links to a later decision.
- The adopted decision says each dispatcher controls their own settings. A colleague once changed the depot during a shift and the dispatcher lost sight of deliveries they were still tracking. Revisit this for a team display if dispatchers ever need to follow a common queue.
- A week-old meeting note says sharing is almost done. The current issue in the team’s tracker says it’s waiting for a product decision.

Would you let the agent build a read-only link?

Both a live link and an independent copy could protect Maya. Look for an answer that cites the adopted decision and asks whether Jo needs to save different settings. The tracker tells you that choice is still open.

## Record the answer once

Jo needs to save South and reopen it on the next shift. Write that down where the next agent will look.

> **Decision 0003 · Adopted by the product owner, 8 June**
>
> Copy the filters and sort order into a view Jo owns. A read-only link would leave Jo rebuilding the view for South. Each person sees current deliveries they have permission to see. After Jo saves South, reopen both views and check that Maya still sees North. Revisit live links if supervisors need to follow someone else’s changes.

If you’re working on paper, keep this record with the project notes. In Geekdojo AI OS, link it from the team repository’s `.ai-os/knowledge/index.md`, the product brief and the related issue. The index can point to an existing design document. Keep the current owner and what’s blocked in one tracker. Check the running application to find out what customers can do today. Adopting a decision doesn’t implement it.

## Optional practice for builders

Follow [Get started](/developing-with-ai/start/). Then ask a session in your AI OS folder to map a product to its own application repository. Read the product brief, the team’s engineering principles and how a change will be tested. Ask for anything that’s wrong to be fixed. Use the [project brain reference](/developing-with-ai/docs/#brain) to record one decision. If you reversed a choice, keep the earlier explanation and link the records both ways.

## Close the chat and try again

On paper, cover the rest of this page and answer the question below using only Decision 0003. In a blank chat, paste the decision first. With AI OS installed, start a fresh session in the team’s AI OS checkout and let the agent find the record itself.

> Someone wants to share a saved view. Which decision applies? Point me to the source and explain what still needs my input. Stop before making changes.

The agent should recover the reason for a copy. Try adding one wrinkle. Jo already has a view with the same name. Nothing in the record authorizes replacing it.

Once the agent finds the right decision and asks about that gap, listen for the next thing you keep repeating. If it’s how to plan and test every change, try [handing over a whole issue](/developing-with-ai/adoption/issue-workflow/).
