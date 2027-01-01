---
title: "Review & testing"
short: "Review & testing"
description: "Check what passed, who reviewed the change and whether the evidence still applies."
layout: doc-topic
weight: 14
outputs: [HTML]
---

Review starts with the customer behavior promised in the issue. Follow that issue to each application repository, check the exact revisions under review and compare the test results with the acceptance criteria. The [AI OS repository has separate checks](#plugin-checks) for the team’s brain and tools.

## Verify the application change {#verification}

Gather the issue URL and approved plan. Check every affected repository and target branch. Continuous integration (CI) should run on every commit. Each repository defines the required jobs, which events run them and when a skip is intentional.

### Testing your application

1. Run the repository’s own checks in the working copy for the change. Inspect the actual results, number of tests and any skipped cases.
2. Confirm that the test would catch the failure you care about. In a disposable copy, introduce a known fault, confirm the intended check fails, then restore the fix and run it again. [See an example with a CSV export](/developing-with-ai/articles/csv-review/).
3. Check the customer’s actual path through the product. For work involving several stories, the [feature manager](../development/#dev-feature) can group functional tests after integration. The epic manager coordinates checks that cross features. Keep any outstanding checks visible in the handoff.

<details>
<summary>Check GitHub Actions results for one pull request</summary>

For this example, the application requires the same job on both pushes and pull requests. In the AI OS folder, substitute the actual repository, pull request number, target branch, current commit IDs and exact job names.

```sh
python3 scripts/checks.py --repo OWNER/REPO --pr 7 \
  --base-ref main --base CURRENT_BASE_SHA --head CURRENT_HEAD_SHA \
  --expect 'Application tests' --expect-push 'Application tests'
```

The command checks that the pull request is open and out of draft, both revisions match and the named jobs passed on the corresponding events. Check any remaining requirements in the application repository. A missing run, unexpected skip or stale revision needs investigation before integration.

</details>

## Independent review {#independent-review}

Every agent-built change gets a fresh reviewer who didn’t write it. Standard and high-risk changes also get an independent challenge to the plan before approval. High-risk work, such as changing sign-in or deleting stored data, requires a separate verifier to run the cases.

Prepare a brief using `templates/review.md` in the team’s AI OS folder. Include the issue URL, relevant decisions, approved plan and tests, AI OS checkout and revision, and the exact base and head commits for each application. Give the reviewer a separate, clean working copy. [Connect any new review worktree](../multiple-teams/#shared-repo) to the right team before starting a session there.

If [no independent reviewer is available](../troubleshooting/#no-independent-reviewer), keep review pending. If a blocking finding remains after three review rounds, the agent stops and asks the owner how to proceed. An agent’s verdict cannot satisfy a required human approval on GitHub. The owner decides whether to accept outside contributions.

## When you see a pull request {#ready-for-review}

At every autonomy level, agents wait until GitHub confirms a pull request (PR) is out of **Draft** before presenting it to you. You can still review a plan, inspect a proposed change or answer questions while work continues.

Where the repository supports drafts, agents open a draft PR with the issue URL. They check new or edited feedback, resolve blockers and confirm that the required jobs and independent review passed. Before each follow-up push, the agent confirms the same PR is still open. If someone merged it early, the agent checks what landed and reports what remains.

After marking the PR ready, the agent checks its state, revisions and required jobs again, adds the return link to the issue and follows the [merge rules](../autonomy/#autonomy). Under **Deliver**, the owner reviews and merges. Under **Delegate**, the agent can merge eligible changes when the repository permits it.

## When the base branch changes

When another story merges first, refresh the affected branches and run CI again. Reuse a previous review only after a clean refresh with no conflict resolution, an identical implementation diff and current passing CI.

The `scripts/review_diff.py` helper compares the reviewed and current commit pairs. Follow `process/checks.md` in your team repository. Changed code, a manually resolved conflict or uncertain history calls for a fresh review.

## Where the evidence lives {#development-records}

During setup, choose private storage or a separate private repository such as `dev-records` for plans, reviews and test results. The brain keeps lasting decisions and tells agents where to find the handoff.

Ask [`os-view`](../brain/#view-the-brain) for the handoff using a full issue reference. Compare the issue, tested repositories and revisions with the change under review. These records stay out of the brain’s DocFX site.

## Verify the brain and plugins {#plugin-checks}

**Team repository.** GitHub runs `python3 scripts/verify.py` on every branch push and pull request. It checks the bundle and Python tools. Once the team adds records, it also checks the product tree, engineering principles, [decision links](../brain/#product-decisions) and [board connections](../projects/#verify). Use `python3 scripts/verify.py --brain` locally to require a configured brain. An empty decision list is fine.

**Secret scanning.** The team’s own `gitleaks / scan` workflow checks Git history on pull requests and pushes to `main`. If your default branch has a different name, check the push trigger too. Review any finding privately before you share logs.

**Plugin changes.** A product brief edit usually skips plugin tests. Changes to the plugin, marketplace catalogs or their test workflow trigger Claude Code validation and offline board tests. The full set also runs on the first push, manual runs or when GitHub can’t determine the changes.

**Company skills.** When a [company plugin](../custom-skills/#share) is registered and the plugin checks run, CI tests clean installations in both Claude Code and Codex. Verify the versions and installed files, then test the instructions separately with a realistic request.

**Geekdojo template.** Template CI also builds the DocFX viewer and tests the plugins in disposable assistant profiles. It checks that [separate team connections](../multiple-teams/) keep working when one team updates, rolls back or disconnects.
