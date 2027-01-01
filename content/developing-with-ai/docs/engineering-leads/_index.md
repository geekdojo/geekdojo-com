---
title: "Set your engineering standards"
short: "Engineering leadership"
description: "Give reviewers a testable rule, decide which changes need your approval and check whether your team can safely delegate more."
layout: doc-topic
weight: 21
outputs: [HTML]
followup:
  action: Choose an autonomy level
  href: ../autonomy/
---

An engineering standard earns its place when a reviewer can use it to catch a mistake. This walkthrough shows how to turn a customer expectation into a check, prove the check catches a defect and decide who should merge changes in each repository.

## Give reviewers a reason to stop

Choose one failure that would matter to your users. Write down what a user should see and a plausible mistake that a weaker test would miss.

**Worked example.** Dispatch is the command-line tool in [Build your first product](/developing-with-ai/first-product/#story). A dispatcher asks for North’s late deliveries, longest delay first. N17 is 35 minutes late and N42 is 12 minutes late. South’s S03 is an hour late. North must see N17 followed by N42. A test that counts two results can pass with the wrong order or even the wrong depot.

For your own product, ask the assistant to find the relevant [engineering principle](../brain/#the-engineering-principles). If none exists, propose one for the owner to approve. For a ranked list, the rule might read as follows.

> Check the exact identifiers a user sees, in order. People act on the first result. A count alone can hide a ranking error.

Cite the approved rule’s ID in the story and give the reviewer the inputs and expected results.

## Choose who can merge

Decide how much oversight each repository needs. A single product can use all three of these arrangements.

- {{< autonomy 2 >}} You approve the plan. The agent writes and tests the change. You review the code before commit, authorize the push and pull request, and merge it yourself.
- {{< autonomy 3 >}} You approve the plan. The agent opens a pull request and arranges independent review. You review the pull request and merge it yourself.
- {{< autonomy 4 >}} You approve the story plan and decide exceptions. The agent can merge eligible changes after independent review and checks, where the repository permits.

Choose a [shared limit on parallel work](../autonomy/#concurrency) separately. Multiple repositories still draw on the same product limit.

## Test the checks before delegating

If you built the Dispatch command, start with the [working command and tests](/developing-with-ai/first-product/#verify). Otherwise, use a passing test from your own application and a defect you expect it to catch.

1. In a disposable copy of the application, run the unchanged test suite and confirm it passes.
2. Introduce just the defect. In Dispatch, reverse the returned order without changing the expected list.
3. Run the test again. Check that the failure identifies the swapped results. If the test passes or fails for an unrelated reason, strengthen the test before relying on it.
4. Undo only the deliberate change and confirm the tests pass again.

For a real change, verify that the application’s continuous integration checks ran on the push and pull request for the reviewed commit. Save the [review and results](../review/#development-records) with the handoff. If people still catch errors the checks miss, keep human review and add the missed cases. A passing suite never changes the preset on its own.
