---
title: "Decide which customer problem gets a team"
short: "Direct an epic"
description: "Turn a vague request into useful releases. Pause the next feature halfway through and show what a customer can still do."
layout: lesson
weight: 6
outputs: [HTML]
human: "You choose the customer outcome, authorize each feature start and decide what to accept and release."
agents: "An epic manager brings decisions from separate feature teams to one session and checks that the product still works between features."
---

At Geekdojo, a December plan left out the ability to share settings. We could have put several teams of agents to work on that plan, passed every test and still missed what the customer needed.

You’re the product manager in this exercise. The agents work like your Scrum team. They break down the work and demonstrate the result. You decide which customer problems deserve their time.

## Question the plan

Go back to the day before the team built saved views. This time you get to decide which features should exist. A delivery company wants its dispatchers to reuse dashboard views across shifts. The proposed plan has two features.

1. Let each dispatcher save a personal view and reopen it tomorrow.
2. Add a theme editor so dispatchers can recognize their dashboards at a glance.

Write down what you’d ask the dispatchers before starting either feature.

In a fictional interview, Maya explains how she spots the oldest late deliveries at North depot. She sends a screenshot to Jo at South, who rebuilds the view by hand. Sometimes Jo misses the sort order and works through the newest deliveries first.

The personal view helps Maya tomorrow. Neither proposed feature gets Jo through this evening’s handoff.

## Keep each release useful on its own

An *epic* groups features around one outcome. Give the `dev-epic` managing session this revised brief.

> A dispatcher taking over a shift can reuse a colleague’s settings and change the depot without affecting the colleague. Show what each release lets someone do. Bring choices that affect both dispatchers back to me. Wait for my approval before starting each feature.

Defer the theme editor and approve a revised breakdown. You’ll authorize each start separately.

Start **personal views** first. Can Maya sign back in and see North’s oldest late delivery first? Verify that on the combined build. Then authorize **sharing a view**. Each feature manager coordinates the issues underneath it. You still approve each issue plan.

## Bring the tradeoff back to one place

The sharing team needs a decision. Look for an entry like this in the epic session.

> **Waiting for the product owner**
>
> A read-only link follows Maya’s changes. Jo would still need to rebuild the view for South. A copy lets Jo save South but won’t pick up later changes to Maya’s filters. The team recommends a copy. The save dialog and its tests are waiting on this decision.

Choose a copy. Have the manager record why in the project brain and tell both issue owners.

Meanwhile, you have a team free for another feature. New dispatchers want a way to practice with sample deliveries before they take a shift. Would you give that team the theme editor or a practice dashboard? Ask how often new starters need help and what mistakes they make. While you investigate, the sharing team can continue. If you authorize a second start, have both managers check for overlap before reserving work.

## Stop the second feature halfway through

Imagine you turn sharing off and try the test build.

- Maya can reopen her saved North view, with the oldest late delivery first.
- A new dispatcher can still use the ordinary dashboard.
- Jo can see a **Copy** button. Clicking it opens an empty dialog.

Hold the release. The unfinished feature is visible. Have the team restore the previous behavior and repeat the checks. Once the button is gone and the earlier checks still pass, you can consider releasing personal views. The shift handoff is still open.

## Optional practice for builders

In [your AI OS checkout](/developing-with-ai/start/), ask `create-epic` to interview you about a real outcome. Give the approved epic’s URL to [`dev-epic`](/developing-with-ai/docs/#skills). Ask for a recovery plan. Check which features can run together given their teams and shared resources. Close the managing conversation and use the records to reconstruct who’s waiting for you. Compare that account with what’s running.

## Make the acceptance call

Resume sharing in the exercise. Maya sends her view. Jo saves a copy for South, signs in again and sees South’s oldest late delivery first. Maya checks North and finds her view unchanged. Now you have evidence for the handoff. You decide whether to accept it and when to release it.

Try a second customer problem without this example. Come back to one session, explain what you left out, and demonstrate what someone can use if all further development stops today.

When your agents can build two features at once, what happens if both customers need you at the same time? [Choose who gets Friday.](/developing-with-ai/articles/priorities/#friday)
