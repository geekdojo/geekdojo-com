---
title: "Connect a GitHub Project"
short: "GitHub Projects"
description: "Bring a product’s issues together on one board, even when the work spans several repositories."
layout: doc-topic
weight: 10
outputs: [HTML]
---

A GitHub Project tracks the work for one product. During setup, your assistant looks for an existing Project and records its connection in the shared brain. Use this guide to check access, confirm where issues belong and verify the connection before anyone starts work.

## Before you begin {#access}

You’ll need the product’s GitHub owner, access to the repositories that hold its issues and permission to manage the Project. Check the active account and scopes privately with `gh auth status`.

The [GitHub CLI needs the `project` scope](https://cli.github.com/manual/gh_project). If your personal OAuth login lacks that scope, run `gh auth refresh -h github.com -s project` and review the request. For a managed account, follow your organization’s access policy. The CLI can only use Projects your account can access.

## Choose the product’s Project {#connect}

1. For a new team, start with [`os-setup`](../setup/#os-setup). For an existing team, open its AI OS folder and ask the assistant to check the connection for the named product.
2. Review the Project’s URL, owner, visibility and **Status** field. If more than one Project matches, provide the exact URL. Reuse a matching Project.
3. For a new Project, ask the owner to approve the name, hosting account or organization, and audience. Confirm that the new Project is private before adding issues.
4. Review the [eight workflow states](../workflow/#states) with the owner. On a populated Project, inspect existing columns before approving changes. If the Project retains a legacy **Done** column, check **Workflows → Item closed** with the owner so closing an issue won’t overwrite its last status.

If access is missing, leave the connection pending. You can still draft work and file approved issues in repositories you can access. Save the issue URLs for later.

## Check the product brief {#repositories}

Follow `programs.md` to the [product brief](../brain/#the-program-and-product-tree). Its repository list tells the assistant where an issue can live and which codebases it may change.

| Field | What to verify |
| --- | --- |
| **Issue tracker** | The default issue repository, written as `OWNER/REPO`. A bare `#12` resolves here. |
| **GitHub Project** | The URL of the product’s board. |
| **Source** | One entry for each application repository, starting with its GitHub URL. These repositories can also hold issues. |
| **Issue repository** | An optional entry for each additional repository used only to file issues. |

The **short name** is the product brief’s filename without `.md`. For example, `products/dispatch.md` gives you `dispatch`. The connection in `.ai-os/boards.json` records this name, GitHub owner, Project number and default issue repository. Keep credentials out of that file.

## Verify the connection {#verify}

From the team’s AI OS folder, run `python3 scripts/verify.py --brain`. It checks the saved connection against the product brief. Resolve any disagreement before changing the board.

Then [open the board](../board/#open) to check live access. Confirm the product, Project and a known issue’s full reference against GitHub. A successful read of an empty board is valid. If the Project is missing, [check the connection and permissions](../troubleshooting/#missing-project-or-board) before creating anything.
