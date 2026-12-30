---
title: "Update your team’s copy"
short: "Updates"
description: "Evaluate a Geekdojo release, protect your team’s changes and check the version each teammate is using."
layout: doc-topic
weight: 17
outputs: [HTML]
---

Your team chooses when to adopt a Geekdojo AI OS release. The owner reviews a proposed upgrade to the shared repository. Once it lands, each teammate refreshes the assistants they use with that team. Your application repositories and other AI OS installations keep their existing versions.

## How updates work {#updates}

Every Monday, the team’s GitHub Actions workflow checks for a stable release. When one is available, the workflow opens an issue in the team’s AI OS repository and assigns the [designated administrators](../administration/#administrators). It links to the release notes and tells them how to start a review. Record the decision in the issue. Once closed, the notice stays closed for that release. The workflow leaves product boards alone. If your Project imports issues automatically, exclude release notices from that rule.

The check needs GitHub Actions and Issues enabled, an administrator list and permission to create issues. If you’re expecting a notice, check the **AI OS release notices** run on the default branch. You can always ask for a manual check in your team’s AI OS folder.

> Check for Geekdojo AI OS updates. Show me our installed version and the latest stable release. Stop after the check.

{{< usage "os-update" >}}

### Read the release notes

`VERSION` uses calendar versioning (CalVer). In `YYYY.MM.MICRO`, the last number counts releases within the UTC month, starting at zero. For example, December’s first two releases would be `2026.12.0` and `2026.12.1`. January starts at `2027.01.0`. Claude Code and Codex display that same version as `2027.1.0`.

Each release includes an `upgrade-guide-for-agents.md` with version-specific instructions. If no stable release exists, there’s nothing to install. If the check fails, the release status is unknown. You can continue working.

## Upgrade your team {#preview-and-install}

<details>
<summary>First upgrade for an older installation</summary>

If your team copied the template before the first stable release, the update skill is missing or the brain uses the older hidden layout, ask your assistant to follow the [first upgrade procedure](https://github.com/geekdojo/geekdojo-ai-os-template/blob/main/process/updating.md#first-upgrade-for-an-older-team). Your assistant verifies a published release in a separate folder and runs the updater from that release. Older tools may be unable to read a CalVer tag. Preserve your team’s records and keep the existing setup. Running <code>os-setup</code> again could overwrite working choices.

</details>

Start from the intended team’s primary AI OS checkout. If you [work with several teams](../multiple-teams/), verify the account, repository and marketplace before proceeding.

1. **Preview.** The owner authorizes a named release for review. The agent checks the release commit, reads any intervening upgrade guides and prepares an isolated working copy. Your team continues to use its existing version.
2. **Reconcile.** Compare the proposed changes with your principles, product briefs, board connections, decisions and local workflows. Resolve conflicts deliberately. Check that [company skills](../custom-skills/) keep their names and versions. If a new built-in skill uses a private name, settle that conflict before proceeding.
3. **Verify.** Review the results of the team’s checks and the rollback plan. Ask which settings would change, which stay local and what still needs attention.
4. **Install.** At every autonomy level, the owner approves the exact reviewed result. The agent rechecks it and follows the team’s branch and review rules. A changed result needs another review. Confirm that the approved revision reached the default branch and passed CI.

<details>
<summary>Check a company plugin against the preview</summary>

From the original clean checkout, substitute the path to the upgrade preview. This command reads the two copies without changing them.

```sh
python3 scripts/updates.py check-company /absolute/path/to/preview
```

If the inventory, marketplace or plugin files differ unexpectedly, stop and reconcile the discrepancy before installation.

</details>

## Receive a team update {#team-members}

When you start development in the team folder, your assistant syncs the repository and checks its local plugin versions against the versions your team approved. If a plugin is out of date, ask for a refresh.

> Show me which plugins this assistant uses for this team. Preview the refresh and preserve my current company plugin choices. Wait for approval before applying it.

Check the account, folder, catalog and proposed versions. Approve only the intended connection. Repeat for the other assistant if you use both. Leave other teams’ installations alone.

<details>
<summary>Inspect the local commands</summary>

From the up-to-date team folder, run the following for Claude Code. Substitute <code>codex</code> for Codex.

```sh
python3 scripts/installations.py check-local claude
python3 scripts/installations.py connect claude
```

Keep <code>--company</code> on the connection command if you already use the company plugin. Review the preview before repeating that command with <code>--apply</code>. If you still use the original shared marketplace, ask the owner to follow the migration instructions in <code>process/installations.md</code> first.

</details>

## Verify the update {#verify}

Open a fresh session in a connected folder. Confirm the active team, the core plugin version and any company plugin’s own version. Ask for a known product and its board, then compare one principle or decision with the current brain. If the product has no decisions, the assistant should say so. A mismatch is a reason to [check the connection](../multiple-teams/#verify) before assigning work.

## Recover from a failed update {#rollback}

**Before installation**, keep the team branch unchanged. Preserve any manual conflict resolutions and have the owner review whether to retry or discard the preview.

**After installation**, ask the owner to review a rollback using the original and integrated revisions. The agent follows `process/updating.md` to prepare a revert, preserve later work and repeat the checks. After the rollback reaches the team, refresh the same connections and verify the product again.
