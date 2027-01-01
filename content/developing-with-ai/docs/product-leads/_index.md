---
title: "Lead a team of agents"
short: "Product leadership"
description: "Choose a customer problem, challenge the agents’ plan and decide what you need to see before accepting their work."
layout: doc-topic
weight: 20
outputs: [HTML]
followup:
  action: Practice an acceptance decision
  href: ../../adoption/epic-planning/ship/#make-the-acceptance-call
---

As product owner, you decide which customer problem deserves the team’s time and what would convince you it’s solved. This walkthrough takes you from two competing requests to a decision about release. You can do it on paper without installing AI OS or filing an issue.

## Choose who waits

Imagine you own Dispatch, a dashboard for delivery teams. Maya sends a screenshot of her North dashboard to Jo at South. Twice this week Jo missed the sort order while recreating it and called the least delayed driver first. Meanwhile, two dispatchers at South sometimes call the same driver within minutes.

Ask the supervisor how they’d manage each problem tomorrow without a software change. Suppose South can assign one caller per shift for a week. Prioritize the dashboard handoff and schedule a review of duplicate calls before the week ends. If one caller can’t keep up, reconsider.

For another decision about competing customer needs, try [Which customer gets Friday?](/developing-with-ai/articles/priorities/#friday). If a priority applies across products, [record it in company strategy](../strategy/#co-strategy).

## Challenge the proposed plan

An epic groups features around a customer goal. Here’s a planning request for the Dispatch example.

> Jo needs to find South’s most overdue delivery at shift change using Maya’s settings. Draft an epic. Show what each feature lets someone do and where the plan could fail. Wait before filing anything.

Suppose the plan proposes saving a view and emailing a copy of the delivery list. Ask what happens if the driver at the top finishes a delivery before Jo reads the email.

Copying the list would leave Jo with stale data. Ask for two features instead. First, Maya can save a personal view. Second, Jo can copy the filter and sort order, select South and see current deliveries.

### Put an approved plan to work

When you’re ready to do this on a real product, start in your [team’s AI OS folder](../setup/). Substitute the customer outcome and product you’ve chosen. Review drafts before authorizing any changes to GitHub.

1. Use [dev-epic-create](../planning/#dev-epic-create) to define the outcome and proposed features.
2. Use [dev-feature-create](../planning/#dev-feature-create) for each feature, starting with the prerequisites. Check the link to the parent epic. In the example, **Share a view** should list **Save a personal view** under [Blocked by](../scheduling/#scheduling).
3. Use [dev-story-create](../planning/#dev-story-create) for the individual changes. Confirm the stories appear as children of the right features on the [product board](../board/). Check where each issue lives and which repositories its implementation will touch.

## Find today’s decision

Give the epic’s GitHub link to [dev-epic](../development/#dev-epic). This session coordinates the feature teams and brings decisions back to you.

> Which decision needs me today? Who’s waiting, what would a day’s delay cost and what do you recommend?

In Dispatch, you decide whether Jo can overwrite an existing view. Require a new name to protect her original. If two teams need the same test account and the manager has permission to use a second one, [let the manager resolve the conflict](/developing-with-ai/articles/priorities/#give-each-request-an-owner).

## Watch a shift change

Ask the teams to demonstrate the outcome with two accounts and invented deliveries. Start each check with two late deliveries at South, one an hour overdue and one 20 minutes overdue.

- **The data stays current.** After Jo saves her South view, mark South’s most overdue delivery complete. When she signs back in, the 20-minute delay should appear first. Maya should still see North.
- **The copy stays independent.** Change Maya’s sort order to shortest delay first. Reopen Jo’s view. Which delivery should she see first if her settings really are independent?

{{< reveal "Check your decision" >}}
Jo should still see the hour-long delay first. If she sees the shorter delay instead, Maya’s change affected her copy.
{{< /reveal >}}

If either check fails, return it to the manager with the result you observed. Once both pass and you’ve reviewed the remaining evidence, you can accept the handoff while holding the release until South has support for the first evening shift. Ask for [epic closeout](../closing/#dev-epic-close) separately when you’re ready.
