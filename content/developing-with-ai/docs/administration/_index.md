---
title: "Manage your AI OS"
short: "Administration"
description: "Set up release notifications, help an engineer join and check that a new session can find the right product."
layout: doc-topic
weight: 22
outputs: [HTML]
followup:
  action: Review the update process
  href: ../updates/
---

As an AI OS administrator, you help the team keep its shared brain and installed tools in sync. Start with the team’s AI OS repository and a product brief you know. You’ll use those records to verify access and the answers a new teammate gets.

## Choose administrators {#administrators}

During [setup](../setup/#os-setup), the assistant proposes the signed-in GitHub account as the first administrator. It asks whether to add anyone else and checks that each person can be assigned an issue in the team repository. Review the names before saving them in `.ai-os/administrators.json`.

Administrators receive [release notices](../updates/#updates). Adding someone to the list only changes who receives those notices. GitHub permissions and the owner’s approval responsibilities stay the same.

If you upgraded from a version without an administrator list, ask the owner to configure it before the next weekly check. Edits affect future notices. To change the list later, ask your assistant to show the current administrators and preview the additions or removals. The owner reviews the change. The list supports one to ten individual accounts. There’s no need to repeat setup.

<details>
<summary>Inspect the administrator list change</summary>

From the team folder, use a GitHub login without the @ symbol. Replace <code>LOGIN</code> and preview the change first.

```sh
python3 scripts/administrators.py configure --add LOGIN
```

Use <code>--remove LOGIN</code> to remove a person. Check the team, permissions and final list, then repeat the approved command with <code>--apply</code>. Follow the team’s normal review process to save the configuration on its default branch.

</details>

## Bring someone onto the team

1. Open `programs.md` and follow the product link. Identify the GitHub Project, issue repositories and sources for the components the engineer will work on.
2. Arrange access to those resources, the AI OS repository and any required private development records. If the engineer works with multiple clients, [check which folders belong to this team](../multiple-teams/#connect).
3. Give the engineer the team repository URL and [join prompt](/developing-with-ai/start/#join). Have them review the account and plugin connection before accepting.

## Check the board together

Have the engineer confirm their active GitHub account privately with `gh auth status`. In the team folder, [open the board](../board/#open) and compare an open story with the product’s GitHub Project. Match the full `OWNER/REPO#NUMBER`, state and assignee. Two repositories can both have a story numbered 12.

For an empty board, compare its owner and Project URL with the brief. If an issue is missing, [verify access and membership](../troubleshooting/#missing-project-or-board) before adding anything.

## Check what a fresh session knows

Choose an approved principle in `engineering/principles.md`. Note its ID, scope and required check. In a fresh session, substitute the ID in this request.

> Find principle [ID]. Which work does it cover and how would we verify it? Show me the source.

The answer should cite the same file and agree on both scope and verification. If it differs, check the active team and revision before changing any records. When the rule itself needs clarification, ask the owner and [record the decision](../brain/#brain-changes). You can [audit the brain](../brain/#drift) in report mode to investigate further.

## Share a company skill

Use a [separate company plugin](../custom-skills/) for internal routines. After the team’s checks pass, ask an engineer who opted in to verify the version in a fresh session and try a harmless example.

## Preview an update

When a release notice arrives, review the notes and the changes that affect your team. The owner approves a preview and decides whether to install the exact result. Afterward, help teammates [refresh their connections](../updates/#team-members).
