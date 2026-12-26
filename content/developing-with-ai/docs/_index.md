---
title: "Geekdojo AI OS reference"
description: "The brain gives every session the context for a decision. The process tells agents how to plan, build and check the work, and when to ask you."
kicker: "Documentation"
layout: reading
outputs: [HTML]
---

[Set up Geekdojo AI OS](/developing-with-ai/start/) with one prompt. Already set up? [Build your first product](/developing-with-ai/first-product/) takes you from a customer request to a working command.

## What the setup prompt does {#plugin}

Your assistant reads the [template README](https://github.com/geekdojo/geekdojo-ai-os-template) and follows `.ai-os/bootstrap.md`. It checks Git, GitHub CLI, Python 3.10 or newer and the plugin commands in the assistant you chose. If anything is missing, it tells you what to install. Sign in through the official tools and keep credentials out of chat.

Before it creates anything, check the GitHub account, private repository name and local folder. The assistant creates your team’s copy from the template with your approval. It installs the plugin from that copy, then uses `os-setup` to interview you about your first product. You can describe an application you haven’t built yet.

<details>
<summary>Inspect the plugin commands</summary>

These are the commands the assistant uses in your team’s AI OS folder. Keep that folder in place. If you need to resume, check the existing marketplace first. Reuse it only when it points to the right folder. Skip any steps that already worked.

**Claude Code**

```sh
claude plugin marketplace list --json
claude plugin marketplace add ./
claude plugin install geekdojo-ai-os@geekdojo-ai-os-marketplace
claude plugin details geekdojo-ai-os@geekdojo-ai-os-marketplace
```

**Codex CLI**

```sh
codex plugin marketplace list --json
codex plugin marketplace add ./
codex plugin add geekdojo-ai-os@geekdojo-ai-os-marketplace
codex plugin list --marketplace geekdojo-ai-os-marketplace
```

If a newly installed plugin is missing from the current session, the assistant can finish setup from the skill file in your team’s checkout. Start a fresh session in that folder to check that all eight skills appear.

</details>

## Where the work lives {#project-setup}

**Team AI OS repository.** Your private team copy contains the shared brain, plugin, issue templates, scheduler and review scripts. It can hold the backlog for several products. Each product brief names its actual tracker. The first-product tutorial uses Issues in the team repository. Under **Settings → General**, enable Issues, turn off automatic closing of linked issues on merge and leave auto-merge off.

**Application repositories.** Each has its own source code, tests, contribution rules and release process. An agent working on an issue in the team repository can open a pull request in a different repository. It has to confirm the destination against the product brief and check the application’s own instructions.

In the team repository, `AI OS verification` runs the bundle checks on every push to `main`. It checks the brain automatically as soon as you add the first records. The `gitleaks / scan` job calls a pinned reusable workflow to scan Git history. Confirm Actions policy permits both workflows and read their logs after the first push. Don’t make them required on `main`. Your agents push the brain straight there, and a required check would block them. Keep application checks separate.

## What every session reads {#brain}

Codex starts with `AGENTS.md`. Claude Code imports the same file through `CLAUDE.md`. Both point to `.ai-os/knowledge/index.md` in your team checkout. That index tells an agent what to read next. A fresh session can follow the same reasoning without a transcript.

### The engineering principles

Use `engineering-principles.md` in the knowledge folder for standards that apply across products. Give each principle an ID, scope, owner, reason and a check a reviewer can perform. Record approved exceptions and when to reconsider them in `standard-exceptions.md`.

For example, **TEST-01** might require checking exactly what a user sees. A test could count two late deliveries and still put the wrong driver first. A reviewer can cite TEST-01 and ask for an ordered list of IDs.

### The program and product tree

A program groups products that serve a shared goal. A product can span several code repositories. The tree in `programs.md` connects the two. Follow the links to the program owner, product brief and repository map.

In the walkthrough, Delivery Operations is the program. Dispatch is the product. Its brief explains how Maya starts her shift, identifies the issue tracker and points to the Dispatch application. The same program could later add a driver app with its own release process.

### Product decisions

Use `decisions/template.md` for choices that affect customers. Give the record a date, owner, number, alternatives and a reason to revisit it. Link it from the index and product brief. When a decision changes, keep the history and link both versions. Leave day-to-day status, priority and assignments in the tracker.

### Keep it current {#brain-changes}

Your agents keep the brain. In any session in your AI OS folder, say what you decided or ask for a new product in plain words. The agent updates the pages, runs the checks and pushes to the default branch. There’s no pull request to approve. It tells you what changed, and Git keeps every version.

For a quick audit, close the chat. Ask a new agent which deliveries Maya can see, which rule applies, where the code belongs and which question still needs an owner. Ask for the supporting pages. A missing answer tells you where to improve the brain.

## The eight skills {#skills}

`os-setup` runs once, for a new team. It interviews the owner, fills in the shared context and connects the working process. It can set up a GitHub Project before there is any application code. Start the assistant in your AI OS checkout. Use `/geekdojo-ai-os:os-setup` in Claude Code or `$geekdojo-ai-os:os-setup` in Codex. Keep that prefix for the other skills.

`welcome` is for each engineer who joins. It connects their computer, introduces the product and its rules and shows which stories are free. They open “Does your team already have one?” on [Get started](/developing-with-ai/start/#join) and paste its prompt, before they have the plugin.

### One story

**create-story** drafts a GitHub issue with a user outcome, example, target application, scope, recovery and acceptance cases. You approve the draft and its destination. **dev-issue** takes the resulting URL, assigns the story to you and moves it to In progress. Then it prepares a numbered plan and says how much review the change needs. After you approve the plan, the builder implements the change and a fresh reviewer challenges it. If something still blocks after three rounds, it stops and asks you.

### One feature

**create-feature** describes a capability a customer can use and the stories it needs. **dev-feature** coordinates the issue sessions, holds conflicting work and checks the assembled feature. For example, one story might protect an existing view while another updates the help page.

### One epic

**create-epic** starts with a customer goal and asks what might be missing. It proposes features that can ship separately. **dev-epic** brings their decisions into one session. You approve each feature start and can stop after a useful release.

Each creation skill files one approved item at a time. A proposed child is still a draft until you approve filing it. In GitHub, link Stories under Features and Features under Epics. A Markdown link alone doesn’t create the parent relationship. A single first story can stand on its own.

## GitHub Projects and the board {#board}

You need access to the tracker and permission to manage the Project. The [GitHub CLI also needs the `project` scope](https://cli.github.com/manual/gh_project). Check your active account and scopes privately with `gh auth status`. If you use a personal GitHub CLI OAuth login and choose to grant that scope, run `gh auth refresh -h github.com -s project` and review the request. For a managed account, follow your organization’s access policy. Authorizing the CLI doesn’t grant access to someone else’s Project.

`os-setup` checks for a matching Project before proposing a new one. You confirm its owner and audience. It gives the Project eight states: Backlog, In progress, Blocked, Built, Validated, Accepted, Shipped and Dropped. The development skills move a story as the facts change, so a story in Backlog is free to pick up. Only you can accept or drop one. The connection in `.ai-os/boards.json` uses the product slug, GitHub owner, Project number and issue repository. Keep credentials out of the file.

In the product brief, check two fields. **Issue tracker** should name the repository where you file stories, such as `OWNER/team-ai-os`. **GitHub Project** should contain the board’s URL. The separate `OWNER/dispatch` repository is where the agent writes the code.

In Claude Code, the plugin’s session hook registers a board command. The command reads GitHub only when you ask. Run `/ai-os-board dispatch` from the AI OS root. In Codex or a terminal, run `python3 .ai-os/boards.py dispatch`. Omit the product to use the first board. Both show a read-only snapshot of up to 100 open items in Project order, with each one’s state and who has it. They leave out work that is closed, shipped or dropped. Run again to refresh. GitHub holds the full board and its views.

If the story is missing, check that the issue belongs to the expected tracker and was added to the correct Project. Verify membership in GitHub before retrying. Add the existing issue once. If you have no Project access, you can keep writing issues and finish the board connection later.

## Verify a change {#verification}

In a fresh AI OS checkout, `python3 .ai-os/verify.py` checks the plugin, files and tools. Once you add records, the same command checks the program and product links, engineering rule and numbered decisions. To require a configured brain, run `python3 .ai-os/verify.py --brain`. It rejects blank templates. For each connected board it checks the product filename, tracker and Project URL against the product brief. It can detect a missing link. It can’t tell you whether a product choice is right.

For application work, run the application’s own commands in its worktree. Inspect test counts and skips. In a disposable copy, introduce a known fault, confirm the intended check fails and restore the fix. Try the [CSV example](/developing-with-ai/articles/csv-review/) to see why the exact failure matters.

Every change gets a fresh reviewer. A riskier plan is also challenged before you approve it. For the riskiest work, such as sign-in, payments or deleting data, a separate verifier runs the cases too.

Give a fresh reviewer the AI OS path and revision, issue URL, approved plan, application base and head commits and a clean checkout. Use `.ai-os/templates/review.md` and keep the private evidence record outside the change. If the application base or head moves, refresh the evidence and review. Missing checks and blocking findings stop the handoff. An agent’s report is separate from a required GitHub approval.

## Schedule work and resume it {#scheduling}

Two issues in separate files can still compete for one test account. Include shared resources, interfaces, affected repositories and real prerequisites in the queue. Run this example from the AI OS checkout.

```sh
python3 .ai-os/schedule.py .ai-os/examples/queue.json
```

An export fix and a message for an empty list can start together. The import test needs the export fix first. A `START` recommendation reserves nothing. The manager records the reservation before assigning a separate session and application worktree. That session claims its story on the board first. If the host can’t start sessions, carry the brief and results between chats yourself.

When you resume, check active work against the tracker and handoffs. A task waiting for review still holds its resources. Verify integration and required checks before releasing work that depends on it.

## Troubleshooting {#troubleshooting}

- **Missing plugin.** Confirm the marketplace points to your own AI OS clone. Check the [installation commands](#plugin), then start a new session at the clone’s root.
- **Wrong application.** Stop before editing. Compare the issue target, registered repository and actual Git remote. Correct the ambiguity with the owner.
- **Missing context.** Check the AI OS checkout and revision. A cached plugin has the skills, while the approved product records live in the team repository. Pass its path to each new session that starts in an application.
- **No independent reviewer.** Prepare the review brief for a fresh session. Leave the change pending until evidence comes back.
- **Missing or stale checks.** Inspect the current revision in the repository that owns the change. Recheck the failing case, passing result and review on the same pair of commits.
