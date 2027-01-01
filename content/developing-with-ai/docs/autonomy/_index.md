---
title: "Autonomy & limits"
short: "Autonomy & limits"
description: "Choose where agents wait for you, how much detail you want in a plan and how many stories can run at once."
layout: doc-topic
weight: 3
outputs: [HTML]
---

An autonomy preset tells your agents which decisions need a human. Start with the decision you want to keep, then set the number of stories that can run together. You can change either setting as your team gains experience or the risks change.

## Which decisions do you want to keep? {#autonomy}

The owner chooses a default during [setup](../setup/#os-setup). The starter suggests **Deliver**. Each preset comes with a limit on how many agents can work on stories at once.

{{< presets >}}

At **Assist**, the agent advises you. From **Implement** onward, agents can write and test code. At **Delegate** and **Direct**, agents can also merge eligible changes after independent review and checks, where repository rules permit. Mandatory human checkpoints still apply.

Even at **Direct**, you approve the plan for a standalone story. An approved feature or epic plan covers only the work it explicitly includes. Agents bring scope changes back to you. The owner retains control of outside contributions, acceptance, production, publication and releases, including merges that publish.

## What will the agent ask me?

At the start of work, the agent identifies the policy that applies to the story, the limit on parallel work and where it will wait for you. At **Implement** you’ll see the proposed edits, tests and risks before you decide whether to proceed. At **Delegate** the agent leads with the customer outcome and a recommendation.

[Compare the same request at all five levels](/developing-with-ai/#autonomy). You can ask for a shorter summary or the full plan and test evidence at any level. The same approvals apply.

**Agents only bring you a pull request once it’s out of draft.** An agent may still ask for a decision or show you the changes before it commits. [See how the handoff works](../review/#ready-for-review).

## How many stories can run at once? {#concurrency}

A product shares one limit across all its features and repositories. A bug fix takes one story slot. Feature and epic managers don’t use story slots, though they still count toward your assistant’s capacity.

Suppose two features each have three independent stories ready. The default **Delegate** limit allows four stories across the two features. **Automatic** uses as many independent stories as your tools and available resources can support. [Dependencies and competing work](../scheduling/#scheduling) can leave slots empty.

The owner can set a number or choose Automatic for the organization or a product. A custom limit survives changes to the preset. Remove the product override to inherit the organization’s limit. With neither override, the preset supplies the limit. At **Assist**, humans implement changes and no story agents start.

## Set a default and make exceptions

A product inherits the organization’s preset unless the owner chooses another. The owner can give an individual repository its own preset when the product allows agent implementation. A story can only add oversight. For instance, you can require a human merge for one story without changing the default for the next one.

**Try a policy preview.** Choose an existing product and one of its registered repositories. Give the assistant their names in your AI OS folder.

> Show me how to use Delegate for this product, keep its API repository at Implement and limit the whole product to two active stories. Reserve sign-in merges for me. Don’t save anything yet.

Check that the API requires a human to review the changes before commit, that every sign-in merge waits for you and that both slots are shared across the product. If the preview matches your intent, the owner can approve it. The assistant records the settings in `.ai-os/autonomy.json`.

### Verify one story

In a fresh session ask who can merge a particular story. Give the agent the full GitHub issue URL and ask it to check every repository the work affects. If an answer surprises you, inspect the inherited preset, story restrictions and exceptions before starting work.

<details>
<summary>Inspect a single target from the command line</summary>

From the AI OS folder, substitute the product’s short name, a code repository and the issue reference. The repository that holds the issue can differ from the repository that changes.

```sh
python3 scripts/autonomy.py --product example \
  --repo example/dashboard --issue 'example/team#12'
```

The report shows the preset, source, story limit and human checkpoints. The agent still needs to check named conditions such as sign-in changes against the actual work. This command leaves GitHub permissions unchanged.

</details>
