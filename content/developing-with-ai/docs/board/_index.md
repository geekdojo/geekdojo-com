---
title: "Using the board"
short: "Using the board"
description: "See who owns each issue, start development and request closeout from the product backlog."
layout: doc-topic
weight: 11
outputs: [HTML]
---

The AI OS board shows open work from a product’s GitHub Project. Claude Code can display an interactive pane alongside your conversation. You can also read the board in a terminal and ask Claude Code or Codex to act on a specific issue.

## Open the board {#open}

Start in the team’s AI OS folder with a [connected GitHub Project](../projects/). Replace `dispatch` with the [product’s short name](../projects/#repositories) from its brief. Omit it to see the first configured board.

- **Claude Code** with the board enabled — run `/ai-os-board dispatch`. In a connected application folder, the pane selects that application’s product and displays the team.
- **Codex or a terminal** — run `python3 scripts/boards.py dispatch`. Run the command again for a fresh snapshot.

Both views show up to 100 open items in Project order, including open **Shipped** issues. They omit closed items, **Dropped**, **Done** and draft pull requests. Check the full `OWNER/REPO#NUMBER`, status and assignee. Two repositories on the same board can each have an issue numbered 12.

## Choose Work or Close {#actions}

In the Claude Code pane, **Work** requests the matching [development skill](../development/). The agent still checks ownership, [dependencies](../scheduling/#scheduling) and approvals. At **Assist**, the agent offers advice and leaves the issue unclaimed.

Once an open issue reaches **Shipped**, refresh to see **Close** in place of **Work**. Only the owner can request [closeout](../closing/#closeout). Shipping never starts cleanup on its own. Closing the GitHub issue requires separate approval.

| Issue type | Work | Close |
| --- | --- | --- |
| Story | [`dev-story`](../development/#dev-story) | [`dev-story-close`](../closing/#dev-story-close) |
| Bug | [`dev-bug`](../development/#dev-bug) | [`dev-bug-close`](../closing/#dev-bug-close) |
| Feature | [`dev-feature`](../development/#dev-feature) | [`dev-feature-close`](../closing/#dev-feature-close) |
| Epic | [`dev-epic`](../development/#dev-epic) | [`dev-epic-close`](../closing/#dev-epic-close) |

In the text view, ask for the skill by name and supply the full issue URL. Confirm that the agent identifies the expected product and repositories. If the team connection changed, start a fresh session first.

## Check missing or stale items {#refresh}

**An issue is missing.** Open the issue in GitHub. Check its state, the repository registered in the product brief and membership in the correct Project. An item can fall outside the first 100 rows. If placement failed, get approval to add the existing issue once. Refresh and check the full reference before retrying.

**A button is missing.** Check the issue type and [Project status](../workflow/#states). If a repository uses a generic type or has no issue types, start the title with `[Story]`, `[Bug]`, `[Feature]` or `[Epic]`. If a recognized type and the title disagree, confirm the correct type before proceeding.

**A refresh is slow.** Treat the previous snapshot as read-only. The pane checks GitHub again before starting a request. If that check takes ten seconds or the action changes, the request expires. Read the refreshed row and choose again. **Retry** reloads the board without repeating an action. If the terminal command times out, check connectivity and your account privately with `gh auth status`.
