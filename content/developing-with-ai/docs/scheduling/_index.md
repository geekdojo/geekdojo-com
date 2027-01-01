---
title: "Dependencies & scheduling"
short: "Dependencies & scheduling"
description: "Find out which stories can start together and why a story can wait even when an agent is free."
layout: doc-topic
weight: 12
outputs: [HTML]
---

A **dependency** means one issue needs a result from another. A **reservation** gives a contributor temporary use of a file, test account or device. AI OS checks both before assigning work. This guide explains where to record a constraint and how to tell when it has cleared.

## Start with the product board {#board}

If you’re setting up the board, [connect the product’s GitHub Project](../projects/#access) first. Otherwise, [view the board in your session](../board/#open) and check the issue, its parent and any **Blocked by** links. A story can show **Backlog** while its entire feature waits for a decision.

## Record prerequisites {#scheduling}

The [planning skills](../planning/) identify dependencies between features and between stories. For each dependency, agree on what would allow the waiting issue to start. That could be an integrated change, a passing test or a decision from the owner.

1. File the prerequisite first. Confirm that both issues belong to the same product, even if different repositories hold them.
2. Review the proposed links and board changes. Once approved, check **Blocked by** on the waiting issue and **Blocked** on its card. A link to a parent alone describes which work belongs together.
3. Before releasing a dependency, have the manager verify the agreed result. A closed issue alone gives no evidence of a passing test. Check for other holds, including those on a parent, before starting work.

If a link or card update fails, compare GitHub with the approved plan. Keep the affected work on hold and retry only the missing step.

## Reserve shared resources

One managing session coordinates starts across the product. It tracks reservations for active agents and people, including work still under review. Two otherwise independent changes might need the same test device. When the first contributor releases it, the second can use it without adding a dependency in GitHub.

### When two repositories share an API {#shared-contracts}

Two stories might change the fields returned by `GET /customers/{id}`. The agent checks how each application implements that request. One story might edit `Controllers/CustomersController.cs` in the API repository. The other might edit `app/api/customers/[id]/route.ts` in the web repository.

The two paths differ. To prevent competing changes to the response format, the manager reserves the same resource ID, such as `contract:customers-read`, for both stories. They take turns.

Use literal file or directory names relative to each repository. The brackets in `[id]` are part of the name. The scheduler rejects wildcards such as `*` and `?`.

## See what’s waiting

Ask your assistant which issues can start together and what’s holding up the others. To inspect the GitHub relationships yourself, run this read-only command in the AI OS folder. Substitute the issue reference and the [product’s short name](../projects/#repositories).

```sh
python3 scripts/frontier.py '#10' --product dispatch
```

Compare the children and blockers with the agreed plan. The manager also checks approvals, the [product’s story limit](../autonomy/#concurrency), available sessions and reservations. A bug uses one story slot. Human work reserves resources without using an agent slot.

### Try the scheduler offline

This example reads an included sample queue. It leaves GitHub unchanged.

```sh
python3 scripts/schedule.py scripts/examples/queue.json
```

```text
START export
START empty-list
WAIT round-trip (needs export)
```

The export fix and the empty-list message can start together. The import test needs the export fix first. If you see a different result, check that you used the original sample file.

A `START` result is a recommendation. The manager must reserve the work before launching a separate issue session. That session checks GitHub again before claiming the issue.

## Validate related changes

[Feature managers](../development/#dev-feature) test related changes together after integration. Epic managers coordinate checks across features. When work resumes, compare the tracker with the latest handoff. Keep any resources still in use reserved, then recalculate which issues are ready.
