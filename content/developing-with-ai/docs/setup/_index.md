---
title: "Set up your team"
short: "Setup & access"
description: "Create a shared AI OS installation or connect to one your team already uses."
layout: doc-topic
weight: 1
outputs: [HTML]
---

The team owner sets up Geekdojo AI OS once. Everyone who joins connects to that same brain and chooses which projects to open in Claude Code or Codex. If your team already has a repository, go straight to [Join your team](#welcome).

## Connect the plugin {#plugin}

Use the [three steps on Get started](/developing-with-ai/start/). Your assistant follows the [template README](https://github.com/geekdojo/geekdojo-ai-os-template) and `process/bootstrap.md`. It checks for Git, Python 3.10 or newer, GitHub CLI and plugin support in your assistant. Sign in through the official tools and keep credentials out of chat.

1. Confirm the GitHub account, destination and folder. The assistant asks before creating a private team repository from the template. Keep it separate from your product repositories.
2. Review what the assistant will install. It gives the team a plugin catalog with a unique name, such as `ai-os-123`, based on the team's GitHub repository ID. Claude Code and Codex each have their own connection to that catalog.
3. Approve the connection for the assistant you use. If the preview names the wrong team, stop and [check the registered folders](../multiple-teams/#connect).

<details>
<summary>Inspect the connection commands</summary>

Only the owner uses <code>--initialize</code>, on the first connection. From the trusted team folder, preview one command.

```sh
python3 scripts/installations.py connect claude --initialize
python3 scripts/installations.py connect codex --initialize
```

Review the account, folder, marketplace and plugin version. To approve, repeat the chosen command with <code>--apply</code>. Omit <code>--initialize</code> when adding another assistant or joining an existing team. The owner includes both updated catalogs, <code>.claude-plugin/marketplace.json</code> and <code>.agents/plugins/marketplace.json</code>, in the same setup commit.

</details>

## Set up the brain and process {#os-setup}

The setup prompt runs `os-setup` in your new team folder. Your assistant asks who uses your product, what they need to do and how you want agents to work. You can describe planned components before any code exists.

{{< usage "os-setup" >}}

**The brain.** Agree on the program, product, owner and first engineering principle. Your assistant records them in the [shared brain](../brain/#files). You can start with no recorded decisions. Adopt, adapt or drop each suggestion. The assistant removes unused examples from working pages. The original illustrations stay in `templates/setup-examples.md`.

**The process.** Choose [where agents stop for you](../autonomy/), how many stories can run together, how you’ll view the brain and where to keep [development records](../review/#development-records). Confirm your [GitHub Project](../projects/) and the repository for filing issues. A pending connection means the board still needs attention.

**Administration.** The assistant proposes the GitHub account running setup to receive release notices and asks whether to [add other administrators](../administration/#administrators). You can change that list later. The owner still decides whether to install an upgrade.

**Optional choices.** Set [company or product branding](../branding/#co-branding), choose storage for creative work or defer both. If you have a team routine to share, set up a [company plugin](../custom-skills/). You can add it later. After setup, use [company strategy](../strategy/#co-strategy) to record priorities across products.

## Check the result {#project-setup}

Open `index.md` in the team folder. Follow `programs.md` to the product brief. In the [practice walkthrough](/developing-with-ai/first-product/#setup), that file is `products/dispatch.md`. For your own product, check three destinations.

- **GitHub Project.** One board tracks the product across all its repositories.
- **Issue tracker.** The default issue repository tells the agent where to look for a reference like `#12`. It can be the team repository. Other registered repositories can also hold issues.
- **Application repositories.** Each component can have its own code, tests, checks and release process. Confirm each relevant source and branch before filing a story that changes it. [See where work lives](../workflow/#where-work-lives).

**Before the first story**, have the owner check **Settings → General** in the default issue repository. Enable Issues, keep auto-merge off and clear **Auto-close issues with merged linked pull requests**. Use a plain issue link in each pull request. A merged change may still need validation, so the story should remain visible on the board.

The owner reviews the setup commit, including both plugin catalogs. After the first push, check that `AI OS verification` and `gitleaks / scan` pass. [Review & testing](../review/#plugin-checks) explains what those checks cover. If a branch rule prevents direct changes, follow your repository’s review process.

Ask the assistant to run `python3 scripts/verify.py --brain` and [verify live board access](../projects/#verify). A configured brain should pass verification. The board should show the expected Project, even if it has no issues yet.

Open a fresh session in the team folder. Ask the assistant to identify your product, explain one principle you approved and list the decisions it will bring back to you. Check the answer against the brief and `engineering/principles.md`. If the assistant can’t find either, [check its connection](../troubleshooting/#missing-context).

## Join your team {#welcome}

Ask the owner for the team repository URL. Replace `[ADDRESS]` in the [join prompt](/developing-with-ai/start/#join) and paste it in a fresh session. Your assistant can follow the team’s own instructions before you have the plugin. It runs `welcome` to connect your computer and introduce the product.

{{< usage "welcome" >}}

Approve the intended team and folders. If the team has a [company plugin](../custom-skills/#install), you can opt in separately. To start directly in an application or worktree, [connect that folder](../multiple-teams/#connect) and [verify the active team](../multiple-teams/#verify).

Check the full issue URL and board status before giving a story to [dev-issue](../development/#dev-issue). If the assistant proposes creating a new brain, stop and check the address and access with the owner.
