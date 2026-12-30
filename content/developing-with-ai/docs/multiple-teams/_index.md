---
title: "Work with two teams on one computer"
short: "Multiple teams"
description: "Connect Claude Code or Codex to the right team for each folder and verify the connection before starting work."
layout: doc-topic
weight: 16
outputs: [HTML]
---

Each team has its own AI OS repository, brain, skills and review rules. A team can manage several products. Each product has one GitHub Project for its work and can span multiple repositories. This guide shows how to connect the folders you open, check which team a session uses and remove a connection when you leave.

A local assistant project is the folder where you start a session. Its connection selects the team. The product’s [GitHub Project](../projects/) is the board where you track work.

## Connect a second team {#connect}

1. **Connect the team first.** Use the [join prompt](../../start/#join) with the second team’s GitHub repository address. For a new team use the [setup prompt](../../start/#setup) instead. Give each team its own AI OS folder.
2. **Choose the application folders.** Confirm that the product brief lists each repository’s GitHub URL under **Source**. In the team’s AI OS folder, ask the assistant to preview the connection for each checkout you’ll open directly.
3. **Review the preview.** Check the team, GitHub account, product and exact folders before approving. Connect Claude Code and Codex separately if you use both. You can opt into [company skills](../custom-skills/#install) separately.
4. **Open a fresh session** in the connected folder. Leave the first team’s conversation open in its own folder. Changing directories in an existing conversation can carry messages from the other team.

Each team has its own plugin catalog, called a marketplace. Its name includes the numeric GitHub ID of the team’s AI OS repository. That keeps two repositories named `team-ai-os` distinct. You can use the same skill names in both sessions.

<details>
<summary>Preview and check a connection from the terminal</summary>

From the trusted AI OS folder, replace the example path with the root of an application checkout. Use `codex` in place of `claude` for Codex. List the connections and preview the change.

```sh
python3 scripts/installations.py list claude
python3 scripts/installations.py connect claude --project /path/to/storefront
```

After checking the preview, repeat the connect command with `--apply` if you approve. Confirm the registered team and product.

```sh
python3 scripts/installations.py resolve claude --project /path/to/storefront
```

</details>

If the application tracks its assistant settings in Git, keep those settings intact. Start in the team’s AI OS folder and direct the agent to the application from there.

## Check both sessions {#verify}

Two clients can each have a story numbered 12. Before asking [dev-issue](../development/#dev-issue) to start work, check the default issue repository for the intended product. For a different repository, supply the full issue URL.

> Which team and product am I working on? Show me the full reference for #12, the product board, each repository the story would change and where you’ll wait for me. Don’t claim the issue.

For example, imagine Acme tracks a storefront change in its team repository and Contoso tracks a billing change alongside the code. Here’s what to look for with their chosen [autonomy presets](../autonomy/).

- **Acme · Storefront.** {{< autonomy 4 >}} The story is `acme/team-ai-os#12` on the Storefront board. The code is in `acme/storefront`. You approve the plan. Agents may merge eligible changes after review and checks.
- **Contoso · Billing.** {{< autonomy 2 >}} The story is `contoso/billing#12` on the Billing board. The code is in `contoso/billing`. You approve the plan, inspect the changes before commit, authorize the push and pull request, and merge the change yourself.

Compare the answers with your [product briefs](../brain/#the-program-and-product-tree) and [boards](../board/#open). Check the signed-in account privately with `gh auth status`. If anything differs, pause work and inspect the exact folder where you started. A nested folder can have its own plugin settings.

**Check client access separately.** Plugin settings don’t restrict the files, credentials or connected services an assistant can reach. Follow each client’s access policy. Use separate computer accounts or isolated environments when required.

## When teams share a repository {#shared-repo}

If two divisions share a sign-in library, its GitHub address alone can’t tell the agent which division owns a change. Confirm the team before connecting that checkout. To work on both at once, use a separate clone and fresh session per team. If several products in one team register that source, specify the product when connecting with `--product SLUG`. Replace `SLUG` with the product’s short name.

For a new Git worktree, [connect its exact folder](#connect) before starting a session there. Workers and reviewers should use the same team, product and brain revision as their manager.

## Disconnect one team {#disconnect}

Finish or hand off work and close the team’s sessions. Ask the assistant to preview which settings, plugins and marketplace it will remove. Keep the brain, application repositories and development records.

To preview removal yourself, [list your connections](#connect) and replace `ai-os-123` with the exact marketplace for the team you’re leaving.

```sh
python3 scripts/installations.py disconnect claude --market ai-os-123
```

The assistant can remove cached plugin files and saved options. Save anything you need and check every path before repeating with `--apply`. If you used Codex too, repeat the preview and removal for `codex`. Open a fresh session in the other team’s folder and [verify its settings](#verify).

## If the brain folder is gone {#missing-folder}

Deleting a folder can leave the assistant’s plugin registration behind. From another trusted, up-to-date AI OS checkout, list the connections for that assistant. Match the old folder path and marketplace, then [disconnect just that registration](#disconnect). If you still need the team, use the [join prompt](../../start/#join) with its existing repository address.
