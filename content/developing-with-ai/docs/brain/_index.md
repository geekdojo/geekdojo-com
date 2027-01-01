---
title: "The shared brain"
short: "Shared brain"
description: "Give each new session the product decisions and engineering rules it needs to do the work."
layout: doc-topic
weight: 2
outputs: [HTML]
---

The shared brain is the set of pages in your team’s AI OS repository that explains what you’re building, who makes decisions and which rules apply. Use it to trace a decision to its owner, check which repositories belong to a product and give a new session the same context as the last one.

## What every session reads {#brain}

Start at `index.md` in the team’s AI OS folder. Codex follows `AGENTS.md` to get there. Claude Code reads those instructions through `CLAUDE.md`. The assistant follows the links relevant to the request, including the product brief, its program, applicable engineering standards and decisions.

Before starting directly in an application folder or a new Git worktree, [connect that checkout](../multiple-teams/#connect). [Verify the active team, product and account](../multiple-teams/#verify) in a fresh session. If you can’t connect the folder, start in the trusted team AI OS checkout and point the agent to the application from there.

## Find your files {#files}

Use the index to locate the record that answers your question. The paths below start at the root of the team repository.

<dl class="roles">
  <div><dt>Company</dt><dd>Open <code>company/</code> for <a href="../strategy/#co-strategy">customers, goals and priorities</a>.</dd></div>
  <div><dt>Programs</dt><dd>Look in <code>programs/</code> for goals and constraints that related products share.</dd></div>
  <div><dt>Products</dt><dd>Each brief in <code>products/</code> names the users, owner, tracker and application repositories.</dd></div>
  <div><dt>Engineering</dt><dd>Check <code>engineering/</code> for team principles and approved exceptions.</dd></div>
  <div><dt>Decisions</dt><dd>Follow a numbered record in <code>decisions/</code> to see who made a choice and why.</dd></div>
  <div><dt>Branding</dt><dd>Use <code>branding/</code> to find <a href="../branding/#co-branding">company and product guidance</a>.</dd></div>
</dl>

The process lives alongside these records. Open `process/` for procedures and `templates/` for reusable forms. Find [skills](../skills/) in `plugins/` and the tools they run in `scripts/`. The hidden `.ai-os/` folder holds configuration and metadata.

## The program and product tree

A **program** groups products that share a goal. A **product** is what a customer uses. A **repository** holds files for part or all of that product. A product can span many repositories.

Rasputin, for example, has a [control plane](https://github.com/geekdojo/rasputin-control-plane), a [node operating system](https://github.com/geekdojo/rasputin-os) and a [firewall](https://github.com/geekdojo/rasputin-openwrt-firewall). Each has its own code and checks. One product backlog coordinates the work.

Follow `programs.md` to the relevant briefs. The assistant uses `programs/_template.md` and `products/_template.md` when adding records. The program links to each product and each product links back to its program.

In a [product brief](../projects/#repositories), check three things.

- **GitHub Project** links to the product’s one board across repositories.
- **Issue tracker** identifies the default repository for issue numbers such as `#12`. Other registered repositories can also hold issues.
- **Source** identifies an application repository. Each codebase has its own entry, with its branch, checks and delivery rules.

[See where work lives](../workflow/#where-work-lives) to understand how a single issue can lead to changes in several repositories.

## The engineering principles

Use `engineering/principles.md` for standards a reviewer can check. Give each principle a unique ID, scope, owner, reason and test. List approved exceptions and when to reconsider them in `engineering/standard-exceptions.md`.

IDs beginning with `EXAMPLE-` belong to illustrations in `templates/setup-examples.md`. When you adopt a rule, give it a team ID and [update the references](../troubleshooting/#an-example-appears-as-a-team-rule). See how to [test whether a rule catches a defect](../engineering-leads/#test-the-checks-before-delegating).

## Product decisions

Record a choice when future work depends on it. A new brain can start with no decisions. Leave the list empty or write **No decisions yet** until the first choice applies.

Use `decisions/template.md` to create a numbered record. Include the date, owner, status, alternatives and a reason to revisit the choice. Preserve the difference between what the owner decided and why.

- **Decision.** Summarize the agreed behavior and its limits.
- **Owner’s words.** Use a safe, exact quote or write `Not recorded`. Put a confirmed summary under **Decision**.
- **Rationale.** Use `Owner stated` for a reason the owner gave, `Owner confirmed` for one they explicitly endorsed, or `Not stated` if the reason is unknown. Approval to proceed alone leaves the reason open.
- **Agent inference.** Label any useful hypothesis separately. An agent’s guess cannot establish a requirement.

Under **Applies to**, put direct Markdown links to affected product briefs on one line, separated by commas. For a choice covering every product in a program, link the program brief instead. Link back to the decision from the index and each directly named brief. Remove any stale **No decisions yet** note.

When a decision changes, preserve the history and link both versions. Keep current status, assignments and priorities in the tracker. [Try recording a decision](../../adoption/project-context/decision/#record-the-answer-once) in the tutorial.

<details>
<summary>Find a decision by keyword</summary>

Search in your editor or run this command in the AI OS folder. Replace `export` with a term from your product.

```sh
git grep -in export -- programs products decisions
```

Check the status, owner and scope of each match. An earlier decision may link to a replacement.

</details>

## Keep it current {#brain-changes}

Tell the assistant what you decided and which products it affects. For routine updates the agent checks the pages with `python3 scripts/verify.py --brain`, commits the changes and pushes to the team’s default branch under the team’s permissions. [GitHub runs verification again](../review/#plugin-checks). It checks local links and structure, including missing briefs in the tree. Only the owner can confirm the meaning of a decision.

To check the result, open a new session and ask it to explain a choice you know and cite the supporting pages. If the choice is still open, expect the assistant to say so. For a stale answer, [verify the connection and revision](../troubleshooting/#missing-context).

## os-view {#view-the-brain}

Use `os-view` to read the current local copy of the brain. Ask for a named brief, principle or decision. Viewing leaves the checkout unchanged.

{{< usage "os-view" >}}

- **Markdown** is the default. Open the original file in your editor or follow its link on GitHub.
- **Local website with DocFX** adds search and navigation in a browser on your computer. You need the .NET SDK and DocFX. Ask before installing them on a managed computer.

Request either view for a single lookup. The owner can change the default separately. To explore the [design system](../branding/#co-design-system), ask for its interactive viewer. That viewer runs separately from DocFX.

<details>
<summary>Check the local website by hand</summary>

In the team’s AI OS folder, check the tools and start the viewer. If a tool is missing, see the [DocFX quick start](https://dotnet.github.io/docfx/).

```sh
dotnet --list-sdks
docfx --version
python3 scripts/view.py --mode docfx
```

Open the local link the command prints. Stop the server with Ctrl+C and start it again to include changes. If the build fails, review the reported error and use `python3 scripts/view.py --mode markdown` to find the original index. You can pass a page path relative to the team folder after `view.py`.

</details>

## os-drift-audit {#drift}

Use `os-drift-audit` to compare one product or topic with the code integrated into its repositories. Ask for a report first and check the revisions and evidence behind each finding.

{{< usage "os-drift-audit" >}}

- **Report** is the default. The agent explains the discrepancies and proposes corrections without changing files, issues or boards.
- **Automatic repair** allows the agent to commit and push verified factual corrections to the brain after at least two of three independent reviewers agree. A renamed button can qualify. Conflicting decisions, policy questions and brand discrepancies go back to the owner. The audit leaves application code alone.

The owner chooses the audit mode independently of development autonomy. You can request a report for any run. Setup records the viewer and audit preferences in `.ai-os/preferences.json`. It schedules no audits. Run `python3 scripts/preferences.py` in the AI OS folder to inspect the current settings.
