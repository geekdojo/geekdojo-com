---
title: "Set company priorities"
short: "Strategy"
description: "Give agents a way to weigh competing requests and a reason to bring a decision back to you."
layout: doc-topic
weight: 4
outputs: [HTML]
---

Company strategy tells an agent which customers to prioritize when two good requests compete for the same resources. This guide shows how to record a tradeoff, name the person who can change it and check whether a new session recognizes when to reconsider it.

## co-strategy {#co-strategy}

After [team setup](../setup/#os-setup), use `co-strategy` in your AI OS folder to draft or revise the priorities that apply across products. If you already have a strategy document, give the agent the approved source and ask for a linked summary.

{{< usage "co-strategy" >}}

### Start with two requests

Pick two real requests you can’t meet at the same time. Explain who would benefit from each, who would wait and what you know about the cost of waiting. Ask for a draft.

> Rank these requests against our current goals. Show me what would change for each customer and what evidence would reverse the recommendation. Ask about missing information before making assumptions. Keep the draft in chat.

The agent asks one question at a time to fill material gaps. Check that the draft names an observable outcome, the affected programs and products, the priority order, a review date and the person responsible for revisiting it. Resolve conflicts with existing commitments before saving.

### Save the approved choice

Once the company owner approves the summary and the update to the [shared brain](../brain/#brain-changes), the agent saves `company/strategy.md`. Follow the links from both `index.md` and `company/index.md` to verify the same strategy appears in each place. Check the links from the strategy to the relevant program and product briefs.

The skill leaves product decisions, GitHub issues and board order unchanged. Use [dev-epic-create](../planning/#dev-epic-create) separately when a priority is ready for planning.

## Try the decision in a fresh session

Start a new conversation in the team folder. Give it the two requests without repeating your choice. Ask which should come first and why. Then supply a change in circumstances that would trigger a review.

For example, a company might prioritize clearer driver instructions over a mileage report while the team can still calculate mileage by hand. If its strategy calls for review when payroll is delayed, ask what happens after a late payroll.

The assistant should cite the recorded condition, explain who would wait if priorities changed and bring the choice back to the owner. If it guesses or overlooks the condition, check the saved wording and links before starting work.
