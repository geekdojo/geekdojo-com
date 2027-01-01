---
title: "How work flows through Geekdojo AI OS"
short: "From backlog to done"
description: "Find a request, check what the team has delivered and see which decisions still belong to you."
layout: doc-topic
weight: 8
outputs: [HTML]
---

Geekdojo AI OS uses GitHub Issues to describe work and one GitHub Project to track it across a product’s repositories. This guide explains how to follow an issue from the backlog to release, read its status and tell when a customer can use the result.

## Where work lives {#where-work-lives}

Start with the product brief in the [shared brain](../brain/#the-program-and-product-tree). It explains who the product serves, links to decisions that guide the work and tells agents where to look.

- **GitHub Issues** hold the requests, acceptance criteria and progress. Each issue belongs to one repository. A number like `#12` refers to the product’s default issue repository. A full reference such as `OWNER/REPO#12` identifies the repository as well.
- **The [GitHub Project](../projects/)** brings the issues together on one product board. Use it to see priorities, assignments and what’s waiting.
- **Application repositories** hold the code and tests. A story can change several repositories. Each pull request links back to the story, even when the team filed it elsewhere.

Rasputin, for example, has separate repositories for its control plane, node operating system and firewall. A feature that touches all three still belongs on the same Rasputin backlog. Each repository runs its own checks.

## How issues fit together {#hierarchy}

An **epic** describes a customer goal. A **feature** delivers a useful part of that goal. A **story** describes one change you can check. A **bug** records a defect. A small request can start and finish as a single story or bug.

The diagram shows how a team might break down a request to share dashboard settings. Each row represents a separate GitHub issue.

<figure class="work-tree">
  <figcaption>Example · GitHub issue hierarchy</figcaption>
  <ul role="list">
    <li><span><b>Epic</b> Share dashboard settings</span>
      <ul role="list">
        <li><span><b>Feature</b> Save a view</span>
          <ul role="list">
            <li><span><b>Story</b> Name a view</span></li>
            <li><span><b>Story</b> Restore a saved view</span></li>
          </ul>
        </li>
        <li><span><b>Feature</b> Share a view</span>
          <ul role="list">
            <li><span><b>Story</b> Copy a view</span></li>
            <li><span><b>Story</b> Protect existing views</span></li>
          </ul>
        </li>
      </ul>
    </li>
  </ul>
</figure>

GitHub’s **sub-issue** links show what belongs together. **Blocked by** links show what has to happen first. Both features belong to the same epic, but sharing has to wait until saving works.

## From backlog to done {#states}

The board’s **Status** field tells you how far the work has progressed. Most changes follow this path.

<ol class="work-states" role="list">
  <li><strong>Backlog</strong><span>The team has agreed on the work. No one has claimed it yet.</span></li>
  <li><strong>In progress</strong><span>Someone has taken responsibility for the work. It stays here through planning, implementation and review.</span></li>
  <li><strong>Built</strong><span>The changes have landed on the target branches. The team still needs to demonstrate the result.</span></li>
  <li><strong>Validated</strong><span>The team has shown that the behavior works where customers will use it.</span></li>
  <li><strong>Accepted</strong><span>The owner has explicitly confirmed that the result meets the request.</span></li>
  <li><strong>Shipped</strong><span>A release containing the change has reached users.</span></li>
</ol>

To confirm availability, look for **Shipped** and the release recorded on the issue. If a release precedes acceptance, the team records **Shipped** and tells the owner that acceptance is still pending.

Two other states explain why work stopped.

- **Blocked** means a prerequisite or outside decision is holding up the work. A [blocked feature](../scheduling/#scheduling) also holds its stories, even when their own cards say Backlog.
- **Dropped** means the owner decided to stop pursuing the work. The issue records why.

## Who manages the work? {#responsibilities}

The owner chooses the goal and the [level of autonomy](../autonomy/). The [planning skills](../planning/) draft the issues. After filing, choose the [Software Development skill](../skills/#software-development) that matches the work.

- [`dev-story`](../development/#dev-story) builds a change and checks it against the story’s acceptance criteria.
- [`dev-bug`](../development/#dev-bug) reproduces a failure and checks that the fix prevents it from recurring.
- [`dev-feature`](../development/#dev-feature) coordinates related issues and checks that the pieces work together.
- [`dev-epic`](../development/#dev-epic) coordinates feature managers and checks the customer’s goal across features.

The owner decides whether to accept, drop or release work at every autonomy level.

### When is the issue closed?

An issue can be **Shipped** and still be open. Only the owner can request [development closeout](../closing/#closeout). It checks the evidence and, where permitted, cleans up working copies. At **Assist** or whenever a human owns implementation, the agent only reports findings and recommends cleanup. Closing the GitHub issue takes separate owner approval.
