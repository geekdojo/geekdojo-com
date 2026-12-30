---
title: "How does my company create and distribute custom skills with Geekdojo AI OS?"
browserTitle: "Create and distribute custom skills with Geekdojo AI OS"
short: "Custom skills"
referenceTitle: "Create and share custom skills"
description: "Give your team its own plugin in the shared brain. Everyone can use the same skills in Claude Code and Codex, and you choose when to update them."
layout: doc-topic
weight: 6
outputs: [HTML]
---

A company plugin lets your team share its own routines without changing the Geekdojo AI OS plugin. You’ll create a skill, verify the plugin in the team repository and let teammates choose which assistants should load it. One plugin can hold many skills.

## Pick one routine {#routine}

Start in your private or organization-internal AI OS folder. During [setup](../setup/#os-setup), choose to add a company plugin. You can also return to this step later. If your team already has a company plugin, [add a skill to that plugin](#update).

Pick a task people repeat and define its boundaries. This example turns delivery notes into a draft for the next shift. Use the sample names in a practice copy. For a working team, supply your own company name, routine and reviewed instructions.

> Help me create a company plugin called dispatch-team. Our first skill, shift-handoff, should draft a handoff from the notes I give it. Show me the instructions and the files you’d change before you write anything.

## Write the skill {#write}

Choose distinct plugin and skill names. Use lowercase letters and digits with single hyphens between words. Keep each name to 64 characters or fewer. Check the [built-in skill names](../skills/) and any local skills for conflicts. The Markdown filename should match the skill name, as in `shift-handoff.md`.

Give the assistant the input, expected result and actions to leave to a person.

```markdown
---
name: shift-handoff
description: Draft a shift handoff from the dispatch notes I provide.
---

Group open deliveries by depot. For each one, list the delivery ID,
next action, owner and due time. Mark missing details as unknown.
Omit completed deliveries. If none are open, say so.
Use only the notes provided. Return a draft in chat.
Never send messages or update a tracker.
```

Use fictional notes to test the skill. Everyone with access to the team repository can read the instructions. Keep live customer data and credentials out of the files.

## Share it with the team {#share}

The setup tool creates your company plugin beside `plugins/geekdojo-ai-os/` in the team repository. In this example it creates `plugins/dispatch-team/` at version `0.1.0`. The two plugins have independent release schedules.

<details>
<summary>Preview the files and run the setup commands</summary>

Save the reviewed `shift-handoff.md` one folder above the team’s AI OS checkout. Run this from the checkout’s root to see the proposed changes.

```sh
python3 scripts/company_setup.py dispatch-team --author Dispatch --skill ../shift-handoff.md
```

Check the six paths with the owner. After approval, create the plugin locally. Finish the rest of the brain before running verification.

```sh
python3 scripts/company_setup.py dispatch-team --author Dispatch --skill ../shift-handoff.md --apply
python3 scripts/verify.py --brain
```

</details>

Review and commit **all six files** through your team’s usual process.

- One `SKILL.md` in `plugins/dispatch-team/skills/shift-handoff/` gives both assistants the same instructions.
- Two `plugin.json` files under `.claude-plugin/` and `.codex-plugin/` inside the company plugin specify its name and version.
- One hidden file, `.ai-os/company-plugin.json`, lists the company’s skills and turns on verification.
- Two catalogs, `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`, tell each assistant where to find the plugin.

Check that [AI OS verification](../review/#plugin-checks) reports both plugins on that commit. Teammates get the new files by pulling from the same repository. You don’t need to publish to a public marketplace or copy files into applications.

## Install and try it {#install}

Each teammate chooses whether to install the company plugin. [Joining the team?](../setup/#welcome) Ask `welcome` to walk you through it. If you already use AI OS, run `git pull --ff-only` in your team’s checkout and review the new plugin. Check that [your local marketplace](../setup/#plugin) points to that folder.

Ask the assistant to enable the company plugin in your team’s projects. To preview it yourself, choose the command for your assistant.

```sh
python3 scripts/installations.py connect claude --company
python3 scripts/installations.py connect codex --company
```

Confirm the company name, plugin and folder, then repeat your chosen command with `--apply`. If you [work with several teams](../multiple-teams/), make sure the marketplace belongs to the team sharing the skill.

Check for `dispatch-team` at `0.1.0` alongside Geekdojo AI OS. Start a fresh session, choose `/dispatch-team:shift-handoff` in Claude Code or `$dispatch-team:shift-handoff` in Codex, and give it these notes.

> North depot. D17 delivered. D18 still open. Call the driver by 17:30.

Expect a single open delivery, with its deadline and the missing owner called out.

> **North · D18** — Call the driver by 17:30. Owner unknown.

Confirm that the completed D17 is absent and the assistant sent nothing. If it invents an owner, revise the instructions and try again. If the skill is missing, [check the connection and installed version](../troubleshooting/#missing-plugin).

## Update your skills {#update}

Change the company’s `SKILL.md`. To add another skill, create `skills/<name>/SKILL.md` inside the company plugin and add its name to the list in `.ai-os/company-plugin.json`. Bump both company manifests to the same version, such as `0.1.1`. Keep the Geekdojo AI OS plugin and `VERSION` unchanged.

Repeat the review and checks. Once the change is in the team repository, each teammate who opted in pulls the approved revision and repeats the [connection preview and refresh](#install) for each assistant they use.

> Refresh our company plugin for this team only. Check that this team’s connected projects use the updated version and that my other teams still have their original settings.

Confirm the new version and try the same notes in a fresh session. When you [update Geekdojo AI OS](../updates/#preview-and-install), the assistant checks that your company plugin, its files and both catalog entries stay intact.
