---
title: "Find out what a passing test missed"
short: "Independent review"
description: "Challenge a test with a second browser window, then decide whether the evidence still applies to the change in front of you."
layout: lesson
weight: 4
outputs: [HTML]
human: "You decide which failures put customers at risk and whether the change can proceed."
agents: "A fresh reviewer challenges the change and reruns its tests in a clean copy. Risky work gets a separate verifier too."
---

The report says every check passed. Can you name a mistake that would make one fail? At Geekdojo, we tried a tool that introduced deliberate faults to see if our tests caught them. It reported success after looking in the wrong directory and trying zero faults.

The [`dev-issue` skill](/developing-with-ai/docs/#skills) already calls for independent review. Try judging the evidence yourself.

## Give a reviewer the promise before the fix

In this fictional dashboard, Jo can save a copy of Maya’s view under a new name. The promise is that saving a copy can never replace another view. The builder proposes testing an existing name and an unused name.

Before anyone writes code, give a fresh reviewer the promise and the plan. Ask for a way to lose a view even if both tests pass.

Try the reviewer’s case on paper. Jo has two browser windows open on the same account.

1. In the first window, Jo types *North cover* as the name of Maya’s copy. The name is available.
2. In the second window, Jo saves a South view called *North cover*.
3. Jo returns to the first window and clicks Save.

What should happen in that first window? Choose before you read the sample results.

## Check the view Jo would lose

| Sample run | What Jo sees after reopening *North cover* |
| --- | --- |
| Original build | North. Jo’s South settings were overwritten. |
| Fixed build | South. The first window asks for another name. |
| Check on Save removed | North. The new test fails on the depot. |
| Check restored | South. The test passes again. |

Counting views would miss the failure. There’s one view called *North cover* either way. Checking the depot shows which one survived.

Reading this example lets you judge the test design. Someone still needs to run it against the proposed change. [The CSV fix that passed the wrong test](/developing-with-ai/articles/csv-review/) gives you another way to practice comparing the values that matter.

## Decide which evidence still counts

Suppose the reviewer checked the fixed build yesterday. Today the builder changed the error message. The automated browser test was skipped. Would you merge?

Hold the change. Geekdojo AI OS ties review to both the proposed commit (the *head*) and the target branch’s tip (the *base*). A change to either requires new evidence and fresh review. Even a wording change can affect a browser test that looks for that message. A skipped or missing required check leaves a gap.

## Optional practice for builders

Use the [review and verification instructions](/developing-with-ai/docs/#verification) on a small change in a [configured project](/developing-with-ai/start/). In a disposable copy with synthetic data and no production access, reintroduce a known fault. Record the exact failing assertion. Restore the fix and rerun it.

Give a fresh agent who didn’t write the change a clean checkout for a full review. For risky work, such as sign-in, payments or deleting data, have a separate verifier run the cases too. Keep the reviewed revisions and results in the private record. Resolve blocking findings and missing checks before proceeding to human review and merge.

## Leave a decision for the next person

Write down which customer action you proved, on which version, and what still blocks it. If another person can use that record to decide whether to proceed, [try coordinating several issues](/developing-with-ai/adoption/feature-coordination/). One issue may be waiting for review while another could already be moving.
