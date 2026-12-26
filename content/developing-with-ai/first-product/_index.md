---
title: "Build your first product with Geekdojo AI OS"
description: "Give a dispatcher a way to decide whom to call first. You’ll turn her request into a GitHub story, approve a plan and try the command your agent builds."
kicker: "Hands-on tutorial"
layout: reading
outputs: [HTML]
---

Maya starts her shift at North depot. Delivery N42 is 12 minutes late. N17 is 35 minutes late. Across town, S03 is already an hour late.

**Which driver should Maya call first?** S03 has the longest delay, but it belongs to South. Maya needs N17. That distinction will guide the first decision, the first story and the first test for a small program called **Dispatch**.

## 1. Describe Dispatch {#setup}

<div id="plugin">
{{< ai-assistant >}}
</div>

Already chose Dispatch during setup? [Create the application](#repositories).

If you’re [setting up Geekdojo AI OS](/developing-with-ai/start/), use the brief below when your assistant asks about your first product. If you already have another product, open a session in your team’s AI OS folder, say that you’re adding a product and paste the brief.

> I own a product called Dispatch in the Delivery Operations program. Use `dispatch` as its short name. Maya needs to find the most overdue delivery at her depot. Use invented data. Maya works at North. Even if South’s S03 is an hour late, keep it off her list so she never calls the wrong driver.
>
> Test exactly what Maya sees, including the order of results. Track stories in our AI OS repository. Check for a private GitHub Project called Dispatch backlog. The application will have its own repository later. Show me the plan before making changes.

Read the proposed product brief, engineering principle and dated decision about keeping depots separate. Approve the changes once the agent can explain why S03 must stay off Maya’s list. Reuse the correct board if it already exists. Otherwise, confirm the Project’s owner and audience before authorizing a new board. Finish the setup review before moving on.

## 2. Create the application {#repositories}

Your AI OS repository holds the brain, the process and the issues. Dispatch needs its own repository for the code, tests and automated checks. This example uses `OWNER/team-ai-os` and `OWNER/dispatch`. Substitute your GitHub login or organization for `OWNER` and use your actual AI OS repository name.

Open a new chat in your AI OS folder. Give the assistant this request, replacing `OWNER` and checking that the proposed location is free.

> I want to create a separate private GitHub repository called OWNER/dispatch. Start it with a README and clone it alongside this folder. Show me the destination and ask for approval first. Leave the application code for our first story.

<details>
<summary>Prefer to create the repository yourself?</summary>

Follow this path only if your assistant hasn’t created it. On GitHub, choose [New repository](https://github.com/new). Under the same owner, create a **private** repository called **dispatch**. Add a README to give it a first commit. Leave the template selection empty.

Open a terminal in the folder that **contains** your AI OS folder. Run the following to put the two repositories side by side.

```sh
gh repo clone github.com/OWNER/dispatch
cd team-ai-os
```

</details>

In your AI OS session, ask for the Dispatch brief to be finished. You don’t need a skill for this.

> Verify the GitHub address and default branch of the separate Dispatch checkout at ../dispatch. Register it as the application for Dispatch. Keep issues here in the AI OS repository. The app has only a README. Its first story will add a GitHub Actions job called Dispatch CLI tests. Tell me what you changed.

### Check the board and the brain {#board}

Check that **Issues** is enabled in your AI OS repository and that you can file there. The GitHub Project shows those issues on a board. Check the link from the Dispatch brief to **Dispatch backlog**. Then run these commands in the AI OS folder.

```sh
python3 .ai-os/verify.py --brain
python3 .ai-os/boards.py dispatch
```

An empty board is fine. If the board is missing, [check Project access](/developing-with-ai/docs/#board). <span class="for-claude">In Claude Code, you can also open it with <code>/ai-os-board dispatch</code>.</span>

The assistant pushes the brain straight to the default branch, so there’s no pull request to approve. Check that the [AI OS checks](/developing-with-ai/docs/#project-setup) passed on that commit. Read the brief yourself and ask for anything that’s wrong to be fixed.

### Try a fresh session {#decision}

Start a new chat in your AI OS folder. Give it just this question.

> Who uses Dispatch, why does the depot matter, which engineering principle applies and where do the issue and code belong? Show me where you found each answer.

Look for the records you approved. If the agent guesses, fix the [links in the brain](/developing-with-ai/docs/#brain) before filing work.

## 3. Create a GitHub story {#story}

A story describes one result a customer needs. Select {{< ai-skill "create-story" >}} and describe the result in Maya’s terms.

> Maya needs a command she can run at the start of her shift. Give her the late deliveries for North, most overdue first. Ask me what needs checking. Draft one standalone story for the Dispatch backlog and show it to me before filing.

Decide what happens if two deliveries are equally late or none are late. Compare your draft with this example of the four sections in the **Story** template.

<details class="story-example" open>
<summary>[Story] Show the most overdue delivery at one depot first</summary>

**Outcome**

Maya runs `python3 late.py North` in Dispatch to see which driver to call first. Today the command doesn’t exist.

**Scope**

Work in `OWNER/dispatch` on a branch from its default branch. Use Python and a small built-in set of invented deliveries. Test through the command line. Add a GitHub Actions job called **Dispatch CLI tests** that runs `python3 -m unittest discover -s tests -v` on each application pull request. Leave login, sharing and live data for later. Reverting the story should restore the original README-only app.

**Acceptance cases**

1. Give North two late deliveries, N42 at 12 minutes late and N17 at 35 minutes late. Expect N17 followed by N42, one ID per line.
2. Add South delivery S03 at 60 minutes late and an already delivered North order N09. Neither appears for North. Running the command for South shows only S03.
3. Give West three orders, W03 and W02 at 5 minutes late and W09 at 20 minutes late. Break ties by delivery ID in ascending order. Expect W09, W02, W03 on separate lines.
4. Give East no late deliveries. Expect the message `No late deliveries.`

**References**

Link the Dispatch brief, depot decision and engineering rule about checking visible results. Name the private location for test evidence. The product owner reviews the output before acceptance.

</details>

Confirm that the issue will go to **OWNER/team-ai-os**. Approve filing that one story. Then approve adding it to **Dispatch backlog**. To file by hand instead, choose **Issues → New issue → Story**, paste the approved draft and select the Project.

Open the story in GitHub. Refresh the board and check the same issue appears there. Keep its full URL for the next session. If the board update failed, add the existing issue once.

## 4. Run dev-issue {#first-issue}

Open a fresh AI OS session. Select {{< ai-skill "dev-issue" >}} and replace the bracketed text with the URL you just checked.

> Work on [paste the story URL]. Read the brain and confirm which application should change. Use the separate Dispatch checkout at ../dispatch. Show me the plan and numbered tests. Wait for my approval before implementing.

First the skill assigns the story to you and moves it to In progress, so nobody else starts it. The builder should check the Dispatch repository and prepare a branch and a **worktree**, a separate folder for the proposed change. Grant access to that application folder if needed.

Read the plan. A test that counts two deliveries could pass with N42 first. Ask for the exact IDs and order, the other depot, completed deliveries, ties and an empty result. Check where the code will go and how the new GitHub Actions job will run the tests.

Approve that version of the plan when it covers the story. Ask to see the first test fail because the command is missing, then pass once the agent builds it. Have a [fresh reviewer](/developing-with-ai/docs/#verification) challenge the change independently.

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

Run `python3 -m unittest discover -s tests -v` in the same worktree. Check that every case ran. Review the change, approve the application push and pull request separately, and look for a green **Dispatch CLI tests** run on the exact commit the reviewer checked. If GitHub Actions is unavailable, stop at the local demonstration.

Once the checks and review pass, you decide whether to merge. Tell the same session when you have. It moves the story to Built, and to Validated once it has shown the command working. To try the merged command yourself, run `git pull` in the `dispatch` folder next to your AI OS folder, not in the worktree. Then tell the session whether you accept the result and want the issue closed.

Maya can now make her first call. What if she wants to share her list with another dispatcher? [Try the next product decision](/developing-with-ai/adoption/project-context/) or [see how to coordinate a whole feature](/developing-with-ai/adoption/feature-coordination/).
