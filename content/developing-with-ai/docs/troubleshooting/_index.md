---
title: "Troubleshooting"
short: "Troubleshooting"
description: "Start with the symptom. Check the team folder, permissions and evidence before retrying."
layout: doc-topic
weight: 18
outputs: [HTML]
---

If an AI OS session can’t find the expected skills, product or evidence, start with the first thing that looks wrong. These checks help you identify the affected connection or record and confirm the correction before resuming work.

## Missing plugin

Check the [plugin setup](../setup/#plugin) in the team’s AI OS folder. Start a fresh session there. If the skills appear there but are missing from the application folder, [connect that checkout](../multiple-teams/#connect). Check each new Git worktree separately.

**Moved or deleted the AI OS folder?** [Recover the installation](../multiple-teams/#missing-folder) before reconnecting.

**Missing a company skill?** Pull the team’s approved revision and check `.ai-os/company-plugin.json` for its name. Each assistant needs its own [company plugin installation](../custom-skills/#install). If the version is out of date, [refresh the company plugin](../custom-skills/#update) and try the skill in a fresh session.

## Wrong application

Pause before editing. An issue can live in one repository and require changes in others. Ask the assistant to show the full issue URL, the product’s GitHub Project and the proposed code targets.

For each target, compare **Source** in the [product brief](../brain/#the-program-and-product-tree) with the checkout’s actual Git remote and confirm the intended branch. If [two teams share the source](../multiple-teams/#shared-repo), confirm which team owns the work. Reopen the correct checkout in a fresh session and verify the same details before continuing.

## Missing context

The installed plugin supplies the skills. The team repository holds the product decisions. [Verify the connection](../multiple-teams/#verify) and compare your local brain revision with the team’s approved revision. Ask the agent to cite a known rule and its source. If that source is current but the skills are old, [check the team update](../updates/) for the version your assistant should use.

## An example appears as a team rule

Check the [engineering principles](../brain/#the-engineering-principles) with the owner. If two rules share an ID, confirm which one each reference means before renaming either. Give each approved rule a unique team ID, update references and remove unused setup material from working pages. Keep approved test cases and brand samples. Run `python3 scripts/verify.py --brain` in the team folder, then ask a fresh session to cite the approved rule.

## No independent reviewer

Use `templates/review.md` in your AI OS folder to prepare the [independent review](../review/#independent-review). Include the issue URL, product context, approved plan, expected results and exact application revisions. Leave out the builder’s argument for the change. Keep the work pending until a fresh reviewer returns a verdict on that revision.

## Missing or stale checks

Inspect the current commit in each repository that changed. Recheck any failing case and confirm the required checks passed for the revision you intend to merge. Retain an earlier review only when the [clean refresh conditions](../review/#when-the-base-branch-changes) hold.

## Missing Project or board

[Check Project access](../projects/#access), then confirm the GitHub account and the selected product’s [board connection](../projects/#connect). If a story is missing, open its full GitHub issue URL. Verify membership in the expected Project before adding an existing issue again. [Refresh the board](../board/#open) and check that the repository, number and state match.
