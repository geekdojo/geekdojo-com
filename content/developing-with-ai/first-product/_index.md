---
title: "Build your first product with Geekdojo AI OS"
description: "Give a dispatcher a way to decide whom to call first. You’ll turn her request into a GitHub story, approve a plan and try the command your agent builds."
kicker: "Hands-on tutorial"
layout: reading
sponsorNote: "Got your first story working? Sponsorship helps me keep these examples up to date as GitHub, Claude Code and Codex change."
outputs: [HTML]
autonomy: 3
---

Here to learn the method? [Take the lessons](/developing-with-ai/adoption/) with the examples on screen. This separate walkthrough uses [Deliver](/developing-with-ai/docs/autonomy/#autonomy). You approve the plan, review the pull request and merge it. If you’ve chosen another setting, [compare the five conversations](/developing-with-ai/#autonomy) and ask the agent which decisions it will bring back to you.

Maya starts her shift at North depot. Delivery N42 is 12 minutes late. N17 is 35 minutes late. Across town, S03 is already an hour late.

**Which driver should Maya call first?** S03 has the longest delay, but it belongs to South. Maya needs N17. You’ll turn that distinction into a rule for a product called **Dispatch** when you write its first story.

## 1. Describe Dispatch {#setup}

<div id="plugin">
{{< ai-assistant >}}
</div>

Already set up Dispatch in a practice copy? [Create the application](#repositories).

**Just exploring?** Ask your assistant to walk through the brief below without writing files or changing anything on GitHub. Read along from here.

**Ready to build?** Use the [setup prompt](/developing-with-ai/start/) and ask for a separate private practice copy called `practice-ai-os`. Keep the exercise out of your team’s working brain. Check the destination before approving any changes. When the assistant asks about your first product, give it this brief.

> In this practice copy, I own a product called Dispatch in the Delivery Operations program. Use `dispatch` as its short name. Maya works at North depot. At the start of her shift, she needs to know which driver to call first about a late delivery. Use invented data. Leave the question of which depots to include for our first story.
>
> Test exactly what Maya sees, including the order of results. Track stories in our AI OS repository. Check for a private GitHub Project called Dispatch backlog. The application will have its own repository later. Show me the plan before making changes.

Choose Markdown for a first look, or DocFX if you want a searchable local website. Review the brief and the testing rule, including its new ID. Once you approve them, the assistant saves both in the practice copy and removes unused setup examples from the working pages.

Open `index.md` in `practice-ai-os`. Check that `programs.md` links Delivery Operations to `products/dispatch.md`. Read Maya’s goal there and the testing rule in `engineering/principles.md`. It’s fine for the brief to say **No decisions yet**. The agent should leave the depot question open.

Reuse the correct board if it already exists. Otherwise, confirm the Project’s owner and audience before authorizing a new board. Finish the setup review before moving on.

## 2. Create the application {#repositories}

Your practice AI OS repository holds the brain, the process and the issues. For this exercise, Dispatch starts with one code repository. More components can join the same [product board](/developing-with-ai/docs/workflow/#where-work-lives) later. This walkthrough uses `OWNER/practice-ai-os` and `OWNER/dispatch`. Substitute your GitHub login or organization for `OWNER` and use your actual practice repository names.

Open a new chat in your AI OS folder. Give the assistant this request, replacing `OWNER` and checking that the proposed location is free.

> I want to create a separate private GitHub repository called OWNER/dispatch. Start it with a README and clone it alongside this folder. Show me the destination and ask for approval first. Leave the application code for our first story.

<details>
<summary>Prefer to create the repository yourself?</summary>

Follow this path only if your assistant hasn’t created it. On GitHub, choose [New repository](https://github.com/new). Under the same owner, create a **private** repository called **dispatch**. Add a README to give it a first commit. Leave the template selection empty.

Open a terminal in the folder that **contains** your AI OS folder. Run the following to put the two repositories side by side.

```sh
gh repo clone github.com/OWNER/dispatch
cd practice-ai-os
```

</details>

In your AI OS session, ask for the Dispatch brief to be finished. You don’t need a skill for this.

> Verify the GitHub address and default branch of the separate Dispatch checkout at ../dispatch. Register it as the first code repository in the Dispatch product brief. Keep issues here in the AI OS repository. The app has only a README. Its first story will add a GitHub Actions job called Dispatch CLI tests. Tell me what you changed.

### Check the board and the brain {#board}

Check that **Issues** is enabled in your AI OS repository and that you can file there. The GitHub Project shows those issues on a board. Check the link from the Dispatch brief to **Dispatch backlog**. Then run these commands in the AI OS folder.

```sh
python3 scripts/verify.py --brain
python3 scripts/boards.py dispatch
```

An empty board is fine. If the board is missing, [check Project access](/developing-with-ai/docs/scheduling/#board). <span class="for-claude">In Claude Code, you can also open it with <code>/ai-os-board dispatch</code>.</span>

The assistant pushes the brain straight to the default branch, so there’s no pull request to approve. Check that the [AI OS checks](/developing-with-ai/docs/setup/#project-setup) passed on that commit. Read the brief yourself and ask for anything that’s wrong to be fixed.

### Try a fresh session {#decision}

Start a new chat in your AI OS folder. Give it just this question.

> Who uses Dispatch, which engineering principle applies and where do the issue and code belong? Have we decided whether Maya should see deliveries from South? Show me where you found each answer.

Ask [os-view](/developing-with-ai/docs/brain/#view-the-brain) to open the records you approved. With the example brief alone, the agent should ask you about South. If it cites a rule from the program, check that the rule really applies to Dispatch.

## 3. Create a GitHub story {#story}

A story describes one result a customer needs. Select {{< ai-skill "dev-story-create" >}} and describe the result in Maya’s terms.

> Maya needs a command she can run at the start of her shift. Give her the late deliveries for North, most overdue first. As the Dispatch owner, I want each dispatcher to see only the selected depot so they never call the wrong driver. Even if South’s S03 is an hour late, keep it off Maya’s North list.
>
> Check whether the program already covers that rule. If it doesn’t, record it for Dispatch. Ask me what needs checking. Draft one standalone story for the Dispatch backlog and show it to me before filing.

For a new [decision record](/developing-with-ai/docs/brain/#product-decisions), check that it names you as the owner, gives your reason and links to Dispatch under **Applies to**. Follow the link back from the brief. If the rule already applies through the program, use that record instead of creating a second one.

Decide what happens if two deliveries are equally late or none are late. Compare your draft with this example of the four sections in the **Story** template.

<details class="story-example" open>
<summary>[Story] Show the most overdue delivery at one depot first</summary>

**Outcome**

Maya runs `python3 late.py North` in Dispatch to see which driver to call first. Today the command doesn’t exist.

**Scope**

Work in `OWNER/dispatch` on a branch from its default branch. Use Python and a small built-in set of invented deliveries. Test through the command line. Add a GitHub Actions job called **Dispatch CLI tests** that runs `python3 -B -m unittest discover -s tests -v` on every push and pull request. Leave login, sharing and live data for later. Reverting the story should restore the original README-only app.

**Acceptance cases**

1. Give North two late deliveries, N42 at 12 minutes late and N17 at 35 minutes late. Expect N17 followed by N42, one ID per line.
2. Add South delivery S03 at 60 minutes late and an already delivered North order N09. Neither appears for North. Running the command for South shows only S03.
3. Give West three orders, W03 and W02 at 5 minutes late and W09 at 20 minutes late. Break ties by delivery ID in ascending order. Expect W09, W02, W03 on separate lines.
4. Give East no late deliveries. Expect the message `No late deliveries.`

**References**

Link the Dispatch brief, depot decision and engineering rule about checking visible results. Name the private location for test evidence. The product owner reviews the output before acceptance.

</details>

Confirm that the issue will go to **OWNER/practice-ai-os**. Approve filing that one story. Then approve adding it to **Dispatch backlog**. To file by hand instead, choose **Issues → New issue → Story**, paste the approved draft and select the Project.

Open the story in GitHub. Refresh the board and check the same issue appears there. Keep its full URL for the next session. If the board update failed, add the existing issue once.

## 4. Run dev-story {#first-issue}

Open a fresh AI OS session. Select {{< ai-skill "dev-story" >}} and replace the bracketed text with the URL you just checked.

> Work on [paste the story URL]. Read the brain and confirm which application should change. Use the separate Dispatch checkout at ../dispatch. Show me the plan and numbered tests. Wait for my approval before implementing.

The skill checks the issue repository against the product brief, shows who approves what, assigns the story to you and moves it to In progress. The builder should check the Dispatch repository and prepare a branch and a **worktree**, a separate folder for the proposed change. Grant access to that application folder if needed.

Here’s an example of how a **Deliver** plan might open.

> Maya will run `python3 late.py North` and see N17 first, then N42. I’ll use the invented deliveries in the story and leave live data, login and sharing for later.
>
> I recommend checking the exact output for all four depots. Counting two deliveries at North would still pass if Maya saw N42 first. I’ll run those checks on every push and pull request with **Dispatch CLI tests**.
>
> Since this adds the project’s first CI check, I recommend a high-risk review with a separate verifier. May I build plan v1 in the Dispatch repository and bring you the reviewed change to merge?

Before you answer, read the full plan and numbered tests. Look for the exact IDs and order, the other depot, completed deliveries, ties and an empty result. Check where the code will go and how the new GitHub Actions job will run the tests.

Approve that version of the plan when it covers the story. Ask to see the first test fail because the command is missing, then pass once the agent builds it. Have a [fresh reviewer](/developing-with-ai/docs/review/#verification) challenge the change independently.

<details>
<summary>Compare a real plan and review</summary>

A similar Dispatch trial used a different command and more sample data. The North list was the same.

**Plan, shortened.** Run the command. Expect N17 then N42, one per line. In a disposable copy, reverse the lines and prove the test fails. [Read the plan excerpt](/developing-with-ai/adoption/issue-workflow/plan/).

**Review, shortened.** A verifier found a weakness in the test. The old test missed five deliberately bad line endings. The corrected test caught all five and the command still passed. [See what the reviewer checked](/developing-with-ai/adoption/independent-review/proof/).

</details>

## 5. Try it as Maya {#verify}

Open a terminal in the **Dispatch worktree** the builder reports. Run Maya’s command.

```sh
python3 late.py North
```

You should see two lines.

```text
N17
N42
```

Now run `python3 late.py South`. Only S03 should appear. Then try `python3 late.py West`. An agent could get North right just by sorting the IDs alphabetically. West exposes that mistake because W09 has to come first.

Run `python3 -B -m unittest discover -s tests -v` in the same worktree. Check that every case ran.

At **Deliver**, the agent brings you the application pull request [once it’s out of draft](/developing-with-ai/docs/review/#ready-for-review). Open it then. Follow its link back to the story and check that the story links to the PR. Look for passing **Dispatch CLI tests** runs on both the push and the pull request for the exact commit the reviewer checked. If GitHub Actions is unavailable, stop at the local demonstration.

Ask the agent to verify the current branch and PR revisions [against the application’s checks](/developing-with-ai/docs/review/#verification). Once the checks and review pass, you decide whether to merge. Tell the same session when you have. It moves the story to Built, and to Validated once it has shown the command working. To try the merged command yourself, run `git pull` in the `dispatch` folder next to your AI OS folder, not in the worktree. Then tell the session whether you accept the result and want the GitHub issue closed. When you’re finished testing, ask for [`dev-story-close`](/developing-with-ai/docs/closing/#dev-story-close) to check the evidence and clean up the session’s worktree if it’s safe to remove.

Maya can now make her first call. Open a fresh session in your AI OS folder. Ask why S03 must stay off her list, who can merge the next Dispatch change and where those decisions are recorded. Then try another story on your own product. The next exercises imagine a dashboard that builds on Maya’s command-line tool. [Try the next product decision](/developing-with-ai/adoption/project-context/) or [see how to coordinate a whole feature](/developing-with-ai/adoption/feature-coordination/).
