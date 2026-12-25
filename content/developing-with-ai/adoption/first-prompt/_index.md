---
title: "Can I trust the answer to my first prompt?"
short: "First prompt"
description: "Try a request you can judge yourself. You’ll catch a guess in the answer and give the assistant a better brief."
layout: lesson
weight: 1
outputs: [HTML]
human: "You decide what a customer should be able to do and try it yourself."
agents: "The assistant proposes a solution and explains how you could check it."
---

Type this message, or *prompt*, into a new AI chat. You can also follow along with the sample answers below. No installation or coding required.

> Maya runs the morning shift at North depot. She’s saved a dashboard view called Late deliveries. It shows late shipments for North, oldest first. Jo works at both depots and wants to reuse it on the evening shift at South. Jo must never change what Maya sees. Suggest one way to share the view and tell me how to check it in plain English.

Already developing with AI? [Find the part you’re stuck on](/developing-with-ai/adoption/#where-are-you-stuck). Leading a product? [Review a proposed plan](/developing-with-ai/adoption/issue-workflow/#review-the-proposed-plan).

## Try the answer on Jo’s shift

Your chat may give a different answer to this fictional request. Compare it with this one.

> Give Jo a read-only link to Maya’s view. Jo can open the link and see North’s late shipments, oldest first. Check that the Save button is disabled for Jo. Then reopen Maya’s view and confirm it still shows North.

Imagine Jo sitting down to start work. Which depot’s deliveries are on the screen?

Jo is looking at North. The prompt left out whether Jo needs to follow Maya’s work or use the same setup to run a different depot. Both interpretations fit the word *reuse*.

Go back to the same chat and add the missing detail.

> Jo needs to save South as the depot and come back to it tomorrow. Keep the late filter and sort order. What should each person see when they sign in again?

Compare the new answer with this one.

> Give Jo an independent copy of the view settings. Have Jo change the depot to South and save. Sign out and back in. Jo should see South’s late deliveries, oldest first. Maya should still see North’s late deliveries, oldest first. Both lists should reflect the latest shipment information.

If your assistant proposed a copy on the first try, ask what happens when a shipment arrives. A delivery completed last night should disappear from this morning’s list.

## Choose something you already know how to check

Geekdojo’s first experiment with Claude involved familiar code for Rasputin, a system for running a cluster of computers at home. Knowing what good code looked like made the answer easier to judge. Knowing how Jo starts a shift gives you that advantage here.

Write down your own example before you ask. Keep one sentence about what would make you reject the answer, even if the rest sounded good.

## Optional practice for builders

In a local test project, pick one behavior you know well. Ask for an explanation of how it works. Try it with made-up data, correct the explanation if necessary, then direct one small change and repeat the check. Keep the brief and what you observed. [Set up Geekdojo AI OS](/developing-with-ai/start/) when you want to use the project skills.

## Try a fresh chat

Can you rewrite the request so another person would spot the wrong depot as quickly as you did?

Open a new chat and ask about sharing a view again. If you have to explain Jo’s shift from scratch, [give the next session some project context](/developing-with-ai/adoption/project-context/).
