# geekdojo-com

Source for **[geekdojo.com](https://geekdojo.com)** — the company site.
Hugo builds it (`hugo --minify` → `public/`): the landing and about pages are
plain HTML served verbatim from `static/`, and content sections (currently
[/developing-with-ai/](https://geekdojo.com/developing-with-ai/)) are rendered
from markdown in `content/`. Pushes to `master` deploy to Azure Static Web
Apps; PRs run the same build as a required check.

Run `hugo server` for a local preview. CI uses Hugo 0.164.0 extended.

geekdojo's flagship project is **Rasputin**, the open-source homelab cluster
system — its site lives at [rasputin.geekdojo.com](https://rasputin.geekdojo.com)
([source](https://github.com/geekdojo/rasputin-site)), downloads at
[rasputin.geekdojo.com/download](https://rasputin.geekdojo.com/download/).

The previous DocFx-based "dojo" content site lives on in this repo's git
history (pre-2026 commits).

Site content is [CC-BY-SA-4.0](LICENSE).

Human System is the personal health record product at [hsys.me](https://hsys.me/). [Geekdojo AI OS](https://github.com/geekdojo/geekdojo-ai-os-template) is a standalone team repository for Codex and Claude Code. Its product page, story, six chapters, three-step setup, first product tutorial, reference and field notes live under `content/developing-with-ai/`.

## Add a page to Developing with AI

Only the [product page](content/developing-with-ai/_index.md) uses `layout: landing`.
Keep its default outputs so Hugo builds both the page and the section RSS feed.

For a **dated deep dive**, run `hugo new content developing-with-ai/<slug>.md`.
Check the date and remove `draft: true` when the post is ready to appear on the
site and in the feed.

For an **evergreen article**, create a file such as
`content/developing-with-ai/reviewing-a-plan/_index.md`. Omit `layout` to use
the article template. Level-two headings populate the table of contents.

```markdown
---
title: "Review a plan"
description: "Check an agent’s plan before it starts writing code."
kicker: "Worked example"
outputs: [HTML]
---

## Check the scope

Compare each proposed change with the story’s acceptance criteria.
```

Keep `outputs: [HTML]` for tutorial lessons and docs topics too. Link the new
page from the relevant index so readers can find it.

| Page | Example to copy | Navigation |
| --- | --- | --- |
| Tutorial unit | [Working with AI](content/developing-with-ai/adoption/first-prompt/_index.md) uses the first lesson as the unit landing page. Include `unit` and `outcome`. | Give units consecutive weights from 1. Match each with a question in `problems` in the [tutorial index](content/developing-with-ai/adoption/_index.md). |
| Tutorial lesson | [Specify the output](content/developing-with-ai/adoption/first-prompt/output/_index.md) uses `layout: lesson`. Set `short`, `takeaway` and `bridge` on every lesson. | Give the children of each unit consecutive weights starting at 2. The syllabus, unit menu and previous/next links share that order. |
| Docs topic | [Setup](content/developing-with-ai/docs/setup/_index.md) uses `layout: doc-topic`. Set `short` for the navigation label. | Add the folder name to the relevant `reference` group’s `pages` list in the [docs index](content/developing-with-ai/docs/_index.md). |

## Founder video

The product page and Our Story use the same YouTube upload, configured by
`params.founderVideoID` in `hugo.toml`. The poster loads the embedded player
on demand. The title and chapter links open YouTube directly in a new tab.
The web poster lives at `assets/developing-with-ai/founder.webp`. Keep the
video and artwork masters out of Git.

Before merging the website release, verify signed-out playback, the four
chapter jumps, English captions and the setup link. The release uses the
existing upload. No link changes are needed when its visibility changes.

To hide the episode, clear `founderVideoID`. This restores the written
introduction and hides the chapter links. For local rehearsals only,
`hugo server` accepts a loopback player URL in `params.founderPreview`
with a `start` time in seconds.

## Verify the site

Run these checks from the repository root with Node.js 22 or newer installed.

```sh
hugo --minify --gc --panicOnWarning
python3 scripts/check-canonical-and-rasputin-links.py
python3 scripts/test-links.py
node --test scripts/copy.test.cjs
```

The checks cover routes, fragments, the sitemap and clipboard behavior.
The layout test builds a disposable site with an extra article and verifies
that only the product page uses the landing layout.

In a browser, copy the setup prompt, block clipboard access and try again.
The prompt should be selected and the button should return to “Copy prompt”.

## Keep the skills reference in sync

The reviewed template commit and its skill names live in `data/ai_os_inventory.json`.
Hugo checks `data/skills.yaml` against that inventory without contacting GitHub.
To verify a local clone against the pin, run the following from the site root.

```sh
python3 scripts/template-skills.py ../geekdojo-ai-os-template FULL_COMMIT_SHA
```

To adopt a reviewed commit, append `--write`. Add or update the skill's purpose,
destination, prerequisites, result and related skills in `data/skills.yaml`. Add
`{{< usage "skill-name" >}}` under the matching heading and run the site checks.
Confirm the setup prompt reaches the documented template revision before publishing.
