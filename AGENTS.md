# Cool Matt Games arcade: instructions for AI agents

This file is the rulebook for every AI tool that works here (Claude Code, Codex, ChatGPT).
`CLAUDE.md` imports it. Read `README.md` before making changes.

This repository is the whole of coolmatt.games, the main arcade: finished games and the stable
player experience.

## This repository

| Path | What it is |
| --- | --- |
| `index.html`, `credits/`, `404.html` | The arcade pages. `about/` is only a redirect stub: the About section lives at matt-jones.org, and every "About" link points there. |
| `games/<name>/` | One game per folder, with its script and stylesheet beside its `index.html` |
| `assets/site.css`, `assets/site.js` | The shared look, the play counter, and the sound player (`CMG.sfx`) |
| `assets/gifs/`, `assets/sounds/` | Pixel art and recorded sound effects |
| `assets/monitoring.js`, `assets/monitoring-config.js` | The optional diagnostics |
| `CNAME`, `.nojekyll` | The custom domain. Do not remove or change either. |
| `dns/` | Historical DNS notes. Not published. |

## Commands

```bash
python3 -m http.server 4175      # preview the site from the repository root
python3 .github/scripts/check_site.py   # the check that runs on every pull request
```

There is no build step and nothing to install. The check confirms that local links, anchors,
scripts, stylesheets and images resolve, that every page has a title and a description, and that
every game has a card on `index.html` and a `sitemap.xml` entry. It needs only Python 3.

`pages.yml` publishes the repository as it is, leaving out only `README.md`, `LICENSE`, `dns/`, and
`.github/`.

## Releasing

**Back on the web since 2026-12-22.** Matt asked for the arcade to be public again. The "Deploy to
GitHub Pages" workflow is enabled and has published `main` to coolmatt.games.

From 2026-11-24 to 2026-12-22 the arcade was held back: GitHub Pages served the `pages` branch, which
holds only a page that sends every address to https://matt-jones.org/. That branch still exists.
Confirm that Settings → Pages → Source says GitHub Actions. While it still says "Deploy from a
branch", a push to `pages` would put the redirect back over the arcade. To hold the arcade back
again: disable the workflow and set the source to the `pages` branch.

**Every push to `main` deploys to coolmatt.games** through `.github/workflows/pages.yml`. Merging a
pull request is a production release, so never push to `main` directly.

## Rules for this site

- Every game is original, works with a mouse or a finger, and keeps scores and saves in the
  visitor's own browser. Existing game URLs must keep working.
- The site makes no request to another server unless a visitor turns on diagnostics.
- A new sound needs its maker, license, and source added to `credits/index.html`. Each game falls
  back to its own synthesized beeps when a sound file has not loaded; keep that fallback.
- Every moving image in `assets/gifs/` has a still version for visitors who ask for reduced motion.
- A new game gets its own folder under `games/`, a card on `index.html`, and a `sitemap.xml` entry.
- The code is Apache 2.0. Keep `LICENSE` and attribution intact.

<!-- ecosystem:start
This block is identical in every Matt Jones, LLC repository. Edit the copy in
Matt-Jones-LLC/matt-jones.org first, then copy it unchanged to the other repositories
in the same piece of work.
-->
## The ecosystem

Matt Jones, LLC is the company. Cool Matt Games is its games brand. The three websites, their
repositories, and the services around them are one system: a change in one place often has a
counterpart somewhere else, so check this map before you start.

Status as of 2026-11-22. Confirm anything listed under "Not finished yet" before relying on it.

| Address | Purpose | Repository | Publishes from | DNS at |
| --- | --- | --- | --- | --- |
| matt-jones.org | Company site | `Matt-Jones-LLC/matt-jones.org` | `pages` branch, a copy of `site/` | Squarespace |
| coolmatt.games | Main arcade: finished games | `matt-jones-org/cool-matt-games` | GitHub Actions on every push to `main` | GoDaddy |
| coolmattgames.io | Lab: experiments | `Matt-Jones-LLC/coolmattgames.io` | `pages` branch, a copy of `site/` | GoDaddy |

### Not finished yet

- **coolmattgames.io is not live as the lab.** GoDaddy still forwards the domain to coolmatt.games.
  The lab is reachable only at https://matt-jones-llc.github.io/coolmattgames.io/. Do not write
  that the lab has launched on its own domain.
- **The arcade repository is still under the personal account `matt-jones-org`.** The plan is to
  transfer it to the `Matt-Jones-LLC` organization, keeping its history, license, and Pages setup.

### Services

- **GitHub.** `Matt-Jones-LLC` is the organization and the home for company work. `matt-jones-org`
  is Matt's personal account. New repositories go under `Matt-Jones-LLC` and start private.
- **Hosting.** All three sites are static files on GitHub Pages. There is no server.
- **Email.** Google Workspace on matt-jones.org. Website work never edits the MX, SPF, DKIM, DMARC,
  or verification records.
- **Datadog (US1, `datadoghq.com`).** One Browser RUM application, "Matt Jones LLC Websites",
  covers all three sites. They are told apart by tags:

  | Site | `service` | `env` |
  | --- | --- | --- |
  | matt-jones.org | `matt-jones-company` | `production` |
  | coolmatt.games | `cool-matt-games` | `production` |
  | coolmattgames.io | `cool-matt-games-lab` | `experimental` |

  Diagnostics stay off until a visitor turns them on, and stay off under Global Privacy Control or
  Do Not Track. There is no session replay. Only the application ID and the public client token
  (`pub…`) belong in a repository. Datadog's GitHub and AWS integrations are not connected.
- **AWS.** An account exists and is empty. No site depends on it. Do not create AWS resources or
  move DNS or hosting there unless Matt asks for that specific change: it costs money and nothing
  needs it yet.
- **AI tools.** Claude Code and Codex (ChatGPT) both work in these repositories. `AGENTS.md` is the
  single rulebook and `CLAUDE.md` imports it. Put a new rule in `AGENTS.md`, never only in
  `CLAUDE.md`, so both tools follow it.

### Rules that hold in every repository

- Work on a feature branch and open a pull request. Do not push to `main` or `pages`, and do not
  run a deploy script, unless Matt asks for that release.
- Never commit `.env` files, API keys, application keys, credentials, or local AI-tool sign-in
  state. Setup and startup scripts must never create repositories, commit, push, or deploy.
- Keep production and the lab separate. A lab release must never publish to coolmatt.games. An
  experiment reaches the main arcade only through a reviewed pull request to the arcade repository.
- The sites are plain HTML, CSS, and JavaScript with no build step. Add a framework, a build step,
  or a request to another server only when a real requirement calls for it.
- `assets/monitoring.js` has the same logic on all three sites, and each site has its own
  `assets/monitoring-config.js`. Change the logic on all three together, and keep it opt-in.
- Keep keyboard access, visible focus, reduced-motion support, and narrow-screen layouts working.
- Do not invent employees, customers, testimonials, traction, or services.
- DNS records, domain settings, repository transfers, billing, and third-party integrations are
  Matt's to change. Describe the exact change and ask; do not make it yourself.
- When you finish, say what changed, how you verified it, and what is still not done.
<!-- ecosystem:end -->
