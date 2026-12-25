# geekdojo-com

Source for **[geekdojo.com](https://geekdojo.com)** — the company site.
Hugo builds it (`hugo --minify` → `public/`): the landing and about pages are
plain HTML served verbatim from `static/`, and content sections (currently
[/developing-with-ai/](https://geekdojo.com/developing-with-ai/)) are rendered
from markdown in `content/`. Pushes to `master` deploy to Azure Static Web
Apps; PRs run the same build as a required check.

Local preview: `hugo server` (Hugo 0.164.0 extended — same version CI pins).
New deep-dive: `hugo new content developing-with-ai/<slug>.md` (starts as
`draft: true`).

geekdojo's flagship project is **Rasputin**, the open-source homelab cluster
system — its site lives at [rasputin.geekdojo.com](https://rasputin.geekdojo.com)
([source](https://github.com/geekdojo/rasputin-site)), downloads at
[rasputin.geekdojo.com/download](https://rasputin.geekdojo.com/download/).

The previous DocFx-based "dojo" content site lives on in this repo's git
history (pre-2026 commits).

Site content is [CC-BY-SA-4.0](LICENSE).

Human System is the personal health record product at [hsys.me](https://hsys.me/). [Geekdojo AI OS](https://github.com/geekdojo/geekdojo-ai-os-template) is a standalone team repository for Codex and Claude Code. Its product page, story, six chapters, three-step setup, first product tutorial, reference and field notes live under `content/developing-with-ai/`.

Dated deep dives stay directly under that section and appear in its RSS feed. Use an HTML-only `_index.md` for evergreen pages. Tutorial chapters use the `lesson` layout and sort by weight. Keep their order aligned with the problem statements on the tutorial index. After building, run `python3 scripts/check-canonical-and-rasputin-links.py` to check routes, fragments and the sitemap.

Run `python3 scripts/test-links.py` after the build to exercise broken routes and fragments in a disposable copy. Run `node --test scripts/copy.test.cjs` with Node.js 22 or newer to check clipboard success, denial and retries. In a browser, copy the setup prompt, block clipboard access and try again. The prompt should be selected and the button should return to “Copy prompt”.
