---
title: "Plan the work"
short: "Planning"
description: "Choose a story, bug, feature or epic and review the GitHub issue before anyone starts development."
layout: doc-topic
weight: 9
outputs: [HTML]
---

AI OS planning skills turn customer requests into GitHub issues. This guide explains which skill to use, where the issue belongs and how to check the result before handing it to a developer.

## Before you file {#before-filing}

Start in the team’s AI OS folder. Describe the request and ask your assistant to check three things against the [product brief](../brain/#the-program-and-product-tree).

- **Where will the issue live?** Check the repository, your permission to file there and whether an existing issue covers the request.
- **Which board tracks it?** Check the product’s [GitHub Project](../projects/). If the board connection is pending, keep the issue URL for later placement.
- **Where will the work happen?** Confirm every affected application repository and target branch. Each can have its own [approval rules](../autonomy/#set-a-default-and-make-exceptions). The issue repository can differ from all of them.

Read the proposed title and body with the repository’s audience in mind. Keep private records and internal strategy out of public issues. The owner approves filing, board placement, parent links and dependencies separately. Filing an issue leaves development for a separate request.

<p class="moved-doc" id="create-story">This skill is now <a href="#dev-story-create"><code>dev-story-create</code></a>.</p>

## dev-story-create {#dev-story-create}

Use a story for one observable change. Describe who needs it, what they want to do and how they will know it worked.

{{< usage "dev-story-create" >}}

For a first story, [check the destinations](#before-filing) before approving it. If the product brief lists a planned application, ask your assistant to [record each new repository](../projects/#repositories) and confirm its branch first. The [first-product walkthrough](/developing-with-ai/first-product/#repositories) shows how to do this with one new application.

Give the agent a small example with an expected result. Ask what happens at a boundary and what must keep working. Review the exclusions and how to undo the change. A standalone story needs no parent.

<p class="moved-doc" id="create-bug">This skill is now <a href="#dev-bug-create"><code>dev-bug-create</code></a>.</p>

## dev-bug-create {#dev-bug-create}

Use a bug when existing behavior breaks. If the change still under review fails one of its own checks, [return it to the builder](../development/#when-a-check-fails) first.

{{< usage "dev-bug-create" >}}

Describe the impact, steps to reproduce, version if known, and the expected and actual results. Use invented data. The agent checks for an existing report, then uses the **Development work** form for a new defect. Look for a regression test that fails on the affected build and passes after the fix.

<p class="moved-doc" id="create-feature">This skill is now <a href="#dev-feature-create"><code>dev-feature-create</code></a>.</p>

## dev-feature-create {#dev-feature-create}

Use a feature when several stories or bug fixes deliver one capability. Describe the task a customer should be able to complete once the changes work together.

{{< usage "dev-feature-create" >}}

Review the proposed breakdown, [dependencies](../scheduling/#scheduling) and combined test. Check that customers can still complete their existing tasks if you turn the feature off. After filing the feature, use [`dev-story-create`](#dev-story-create) or [`dev-bug-create`](#dev-bug-create) for each approved new child. File prerequisites first. Link existing work instead of creating duplicates.

Confirm that GitHub lists the children as **sub-issues** under the feature. A link pasted into the description won’t establish that relationship.

<p class="moved-doc" id="create-epic">This skill is now <a href="#dev-epic-create"><code>dev-epic-create</code></a>.</p>

## dev-epic-create {#dev-epic-create}

Use an epic for a customer goal that spans several features. If your team has a [company strategy](../strategy/#co-strategy), check which priority the epic serves and what can wait.

{{< usage "dev-epic-create" >}}

Ask which features can ship independently and what the first release would accomplish. Review the feature dependencies before approving the epic. For each approved feature, use [`dev-feature-create`](#dev-feature-create) to file it under the epic, then work through its stories and bugs. Each issue and relationship needs its own approval.

## Verify the result {#verify}

Open the returned issue URL. Check the full repository and number, the [board entry](../board/#open) and any parent or **Blocked by** links. If the agent reports a partial update, keep the existing URL and resolve the missing step before starting affected work.

When you’re ready, pass the verified issue URL to the [development skill](../development/) for the level you want to manage.
