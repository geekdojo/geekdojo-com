---
title: "Plan, write and review content"
short: "Content"
description: "Choose a Content skill to outline a piece, draft it in your team’s voice or get an independent review."
layout: doc-topic
weight: 7
outputs: [HTML]
---

The Content skills use your team’s product decisions, priorities and brand guidance to help you write for a specific audience. You can start at any stage. If you already have a draft, go straight to [review](#content-review). If you just want to discuss a sentence, ask your question and the assistant will leave the text alone.

Start in the [team’s AI OS folder](../setup/#plugin). Name the product, audience and intended format. Supply the sources the assistant may use and say which details can appear in the finished piece. If your team has [brand guidelines](../branding/#co-branding), check that the assistant has selected the right profile.

## content-plan {#content-plan}

Use `content-plan` when you need to decide what to cover and in what order. Give the agent a question readers bring to the page and the result they should be able to achieve.

{{< usage "content-plan" >}}

To try these skills on a single guide, give the assistant your team’s approved onboarding instructions and a product brief. If either is missing, ask for an outline that marks the gaps.

> Plan a guide for an engineer joining our team. They already have a GitHub account. By the end they should be able to identify the right product board and find their first available story. Give me an outline and list any instructions you can’t verify. Stop before drafting.

Look for a clear starting point, the purpose of each section and a way to check success. If a procedure already exists, link to the step the reader needs. For a series, check that readers can enter at the right point for their experience.

## content-write {#content-write}

Use `content-write` for a draft or a specific revision. Provide the approved outline if you have one. You can also supply the audience, goal and source material directly.

{{< usage "content-write" >}}

> Draft the onboarding guide from this outline and our approved setup instructions. Explain how to tell whether the right board is open. If you can’t verify a step, flag it separately. Return the draft in chat.

Read the opening on its own. Can a new engineer tell what they’ll be able to do? Check that each action has an observable result and that readers know where to get help. If a step relies on an unverified claim, supply the missing reference or narrow the claim before review.

## content-review {#content-review}

Use `content-review` to evaluate an exact draft or a collection of pages. Give the reviewer the intended audience, entry points, draft revision and sources it can check.

{{< usage "content-review" >}}

> Read this guide as a new engineer. Follow the links from setup to the board. Could you identify the right issue if two repositories both have a story numbered 12? Check the instructions against the supplied sources. Report findings without editing.

A fresh reader checks the writing and the evidence separately. Look for the affected passage, the impact on readers, the evidence and the smallest useful correction. If a fresh reviewer is unavailable, the assistant should mark independent review as pending. Recheck the revised passages and their links after a change.

## Decide what happens next

Plans, drafts and reviews stay in chat by default. Ask explicitly for file changes and name the destination. A review leaves the draft untouched. Saving a revision and publishing it are separate decisions. The owner controls publication.
