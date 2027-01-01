---
title: "How we built Geekdojo AI OS"
description: "In six months I went from checking the first code Claude wrote for Rasputin to choosing which customer problems my team of AI agents should tackle next."
layout: reading
sponsorNote: "I’m sharing Geekdojo AI OS for free. If it saves you time, a sponsorship helps me cover the cost of testing new workflows in Claude Code and Codex."
outputs: [HTML]
kicker: "Our story · May–December 2026"
---

In May 2026 I was delighted with the first code Claude wrote for [Rasputin](https://rasputin.geekdojo.com/), the system I’m building to run a cluster of computers at home. By October I’d opened and named 18 coding sessions by hand for one feature. Keeping track of what I’d asked each agent to do was becoming a job in itself.

We built Geekdojo AI OS so coding agents could work from the same design decisions and coordinate whole features. I could leave them working on one part of the product while I decided what to do about another.

If those first prompts were walking pace, directing several features from one conversation in late November felt like doing 200 km/h. Looking back over six months, I can see six overlapping stages in how I got there.

{{< founder-film >}}

## I knew what good code looked like

I’ve been writing code since 1985. When I asked Claude to build some of the plumbing for Rasputin, I wanted to know whether I’d be happy putting my name on the code. The answer was emphatically yes. It was a considerable improvement over the Claude 3.x models I’d tried.

By May 25 I could [send a ping through Rasputin](https://github.com/geekdojo/rasputin-control-plane/commit/fe8301089777a5fffa77ebaa5f91489fbed23f69) from the user interface and see whether it got to the other end. I knew what to look for when I read the code behind it.

That changed how I looked at my backlog. I could [pick out another piece of work I knew how to judge](/developing-with-ai/adoption/first-prompt/) and ask Claude to do it. I still read the code closely. I had doubts about how thoroughly Claude was testing it, and I was the only one who knew how all the pieces were supposed to fit together.

## Every new conversation needed the same explanation

My prompts got longer. I’d explain why I’d made a design decision, work through a change with Claude and then have to explain the decision all over again the next time I opened a session.

We’d started collecting Rasputin’s design notes in late May. Those notes became the model for the [shared project brain](/developing-with-ai/adoption/project-context/) in Geekdojo AI OS. The code could tell a new agent which approach we’d taken. Now it could also look up why we’d chosen it and what would make us reconsider.

Keeping a copy of the backlog there got us into trouble. In August our notes still said we hadn’t started work on a build system we were already using. We left the reasons for our decisions in the brain and pointed agents to GitHub to see where the work stood.

The agent could pick up the design on its own. I was still reminding it how I expected it to work.

## We saved a procedure that worked on real hardware

In June we’d worked out how to set up a Rasputin cluster. I wanted the next session to follow the same procedure. We saved it as a skill, a set of instructions an agent can reuse whenever it takes on that job.

I wanted the same consistency on an ordinary bug fix. I kept editing the project instructions and correcting what Claude remembered between sessions. Even after we [cleaned up Claude’s memory in August](https://rasputin.geekdojo.com/devlog/011-agent-memory-audit/), instructions for individual jobs [started piling up again](https://rasputin.geekdojo.com/devlog/016-agent-memory-reaudit/).

By September I knew how I wanted an agent to [work on a single issue](/developing-with-ai/adoption/issue-workflow/). For a bug report, I wanted it to read the relevant design decisions and bring me a plan. Once I approved it, I wanted to leave the agent to get on with the job and come back with evidence that the fix worked.

## Our test tool reported success without trying a single fault

In July we tried mutation testing. The tool deliberately breaks small pieces of code to see if the tests catch the damage. The first run came back green. The file paths the tool expected didn’t match ours, so it hadn’t tried a single fault. Once we fixed the paths, we saw a test catch the fault we’d introduced.

{{< founder-film 195 "how we checked the tests" >}}

I was missing things too. By September, different parts of Rasputin handled essentially the same sign-in problem in different ways. I’d reviewed each change on its own merits. Getting them consistent again took us into November.

We put our engineering principles in the brain so everyone had the same standards to work from. On September 19 we added a check to Rasputin’s continuous integration (CI) system to flag changes to the code behind our authentication decisions. [It caught a mismatch that evening](https://github.com/geekdojo/rasputin-control-plane/actions/runs/35485988443). We’d changed the code and left the old explanation in place. The change merged seven minutes after the check failed. [The fix](https://github.com/geekdojo/rasputin-control-plane/pull/377) went in 38 minutes after that.

I wanted someone to challenge the design while it was still cheap to change. An agent that misunderstands a requirement can write a perfectly good test for the wrong behavior.

The first version of that skill, which we put together in late September, already had [independent review](/developing-with-ai/adoption/independent-review/). The session I talked to coordinated three other agents. A builder proposed a plan. A reviewer challenged it and wrote test cases. Once I approved the plan, the builder wrote the code. A verifier checked out the finished change and ran those cases independently. Today [`dev-story`](/developing-with-ai/docs/development/#dev-story) and [`dev-bug`](/developing-with-ai/docs/development/#dev-bug) share that approach.

I was surprised at [how quickly the code and tests improved](https://rasputin.geekdojo.com/devlog/017-optimizing-adversarial-ai-development/). That first version cost more and took longer. The builder carried its planning conversation into the build. On one issue I called a halt when we were about to start a sixth round of planning. The previous round hadn’t changed the design. Asking reviewers to explain who would be affected and how made it easier to decide when to stop.

## I became the dispatcher

By September I was trying to keep about 20 sessions straight. I was mixing up conversations and making mistakes.

Then came that October feature with the 18 issue sessions. I needed another session to coordinate testing on the hardware. Two agents could be working on entirely separate pieces of code and still need exclusive use of the same equipment. When we finished I had to go back through the sessions one by one to close them out.

{{< founder-film 322 "how we coordinated a feature" >}}

I asked Claude to use that feature as the model for [`dev-feature`](/developing-with-ai/adoption/feature-coordination/). One managing session took over the coordination I’d done by hand. It could start independent issues straight away and hold back a change that needed code another agent was still writing. If one issue needed a decision from me, the others could keep going.

Once the changes were together, the feature session coordinated a build and checked how the pieces worked as a whole. I could spend more of my time trying the feature the way a customer would.

On November 2 we added a project board beside the conversation in our own Claude Code setup. I’d been leaving Claude to find the next piece of work on GitHub, then coming straight back to Claude to start it. Now I could start a feature with a button. It got very easy to have several going at once.

## Several features needed the same decision

On November 15 I was looking at features we couldn’t finish independently. If a customer had to wait for the last one before they could use the first, I wanted to change the plan.

We call a group of features that serve one customer goal an *epic*. That day we added [`dev-epic`](/developing-with-ai/adoption/epic-planning/) to coordinate the feature sessions. I could make a decision that affected several features in one conversation and have the managing session pass it on to each agent. I wanted a working product I could release after each feature, even if I decided to stop there.

### When to keep human review

In [August I wrote about running Geekdojo](/developing-with-ai/company-of-one/). Back then an agent submitted its code for review in a pull request and I merged it into the project. By late November I realized I’d spent a couple of weeks clicking Merge without reading the code.

Rasputin’s CI was testing sign-in against real services and [loading the console in Chrome](https://github.com/geekdojo/rasputin-control-plane/actions/runs/45296216702). Independent agents were challenging the work before I saw the finished change. I couldn’t recall the last time I’d asked for an edit at that point. I was still finding plenty to change when I read the plans.

On November 24 [we changed our merge policy](https://github.com/geekdojo/rasputin-control-plane/pull/591). On Rasputin an agent could now merge its own eligible pull requests. A fresh agent that didn’t write the change has to review the exact commit, and every CI check has to pass on that commit. The pull request must still be open with no blocking findings or outstanding human decisions. If the agent edited the code again, we repeated both checks and review.

I still approve product plans and decide whether to accept the finished work. I review and merge outside contributions and changes that publish to customers or the public. Production approvals and releases stay with me.

{{< founder-film 479 "when an agent can merge" >}}

If my code reviews were still catching important mistakes, I’d keep doing them. After that green run in July, I’d also want to see the tests catch a known fault before relying on them.

### How Geekdojo AI OS adapts to your project

In December we started packaging the way we worked as [Geekdojo AI OS](https://github.com/geekdojo/geekdojo-ai-os-template). I wanted other teams to start with the same two advantages. A new agent could look up why a product worked the way it did. It could also follow a familiar process for changing it.

At Geekdojo, the brain and the process live together in their own repository. The control plane and other parts of Rasputin each have their own code and checks. [The setup prompt](/developing-with-ai/start/) asks your assistant to record your principles and connect your first board. In [the first product tutorial](/developing-with-ai/first-product/) you’ll see how a story in that board becomes working code in a separate repository. We gave the choices I’d made along the way names. When I was reading every pull request and merging it myself, I was working the way we now call **Deliver**. When I kept the plan review and handed off routine merges, that was **Delegate**.

{{< autonomy 3 >}} &nbsp; I review the plan and the pull request.

{{< autonomy 4 >}} &nbsp; I review the plan and step in when a decision needs me.

I’d happily use different settings in two repositories on the same day. What matters is where my review still catches something. [Try the same request at all five settings.](/developing-with-ai/#autonomy)

### From engineering decisions to product decisions

By December I had ten or more features in progress across two products. In effect, the agents had become my Scrum team and I’d become the product manager. Six months after reading that first bit of code, I was deciding which customer problems deserved the attention of several groups of agents working in parallel.

{{< founder-film 528 "how my job changed" >}}

On December 22 I read an epic plan that left out a way for people to share settings. We’d never written down why they needed it. Every test in the plan could have passed and people still wouldn’t have been able to share their settings. I asked Claude to question me about the gaps before it tried again. Now we have that conversation before the agent drafts an epic plan, and I give the go-ahead for each feature to start.

I spend a fair bit of time on the opposite problem too. AI loves to cut weeds. An agent working on one feature will spot something else that’s well worth fixing and head off to fix it. I find myself asking the same question a lot.

> Is this pertinent to this epic or not? If not, file it in the parking lot (backlog) and we’ll get to it later.

[Start the tutorial at the point where your work gets stuck.](/developing-with-ai/adoption/)
