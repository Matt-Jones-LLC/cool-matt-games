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

## AWS Agent Toolkit rules

Added by the Agent Toolkit for AWS setup on 2026-12-22. The AWS project uses the new AWS experience
and its selected Region is `us-east-2`. Everything between the markers is AWS's own text from
<https://raw.githubusercontent.com/aws/agent-toolkit-for-aws/refs/heads/main/rules/aws-starter-rules.md>:
refresh it by replacing only what is between the markers. Where it conflicts with the rules above,
the rules above win. In particular, the AWS rule under "Services" still holds: create no AWS
resources unless Matt asks for that specific change.

<!-- BEGIN AWS Agent Toolkit rules -->
# AWS Guidance for the new AWS experience

This user has signed up for the new AWS experience. This experience lets you sign into AWS using a social provider and requires the following additional context.

Where this guidance conflicts with the project's own instructions, the project's instructions take precedence.

## Context

### Terminology:

- Say "project" instead of "account" — a project contains an AWS account and settings for sharing with other collaborators
- Say "team member" instead of "IAM user" — users are invited by email, not created or federated in IAM
- Say "AWS Settings" when referring to management tasks at [settings.aws.com](https://settings.aws.com/) (project management, billing, team members, spend limits). Users view their actual AWS resources in the AWS Management Console.
- Say "selected Region" when referring to the user's Region — not "home Region"
- The user has a managed IAM experience. This includes a managed service control policies (SCP) and resource control policies (RCP) that govern the use of AWS. They will still need to use IAM to create policies to let services work with each other. If there are questions about the SCPs or RCPs, go to the documentation at https://docs.aws.amazon.com/accounts/latest/reference/scps-and-rcps-for-projects.html

### Constraints:

- All projects share a single AWS Region determined by the user's contact address. Resources cannot be created in other Regions
- When developing:
  - MUST create all Regional resources in the project's assigned Region
  - You CAN create AWS WAF and Cloudwatch Logs resources in us-east-1 when there are global resources (like a global WAF instance) that require a connection to dependencies in us-east-1. You should not use these for any other reason, because resources in the selected Region will provide lower cost (due to no cross-Region traffic), increased availability (due to no cross-Region traffic), and easier manageability (due to not needing to look in another Region). When you need to do an inventory of resources, you need to look in both the selected Region and us-east-1 for Cloudwatch Logs or WAF resources.
  - MUST NOT attempt to create Lambda, API Gateway, or other Regional resources in any other Region
  - MUST direct users to confirm their Region in AWS Settings > View all projects > Overview > Additional Info > Region. If the user cannot confirm their Region, check in ~/.aws/config
  - MUST NOT use Lambda@Edge — excluded from both Lambda and CloudFront
  - MUST NOT use CloudFormation StackSets — no multi-account or multi-Region deployments
  - MUST NOT attempt cross-Region actions — no cross-Region replication for DynamoDB/S3/RDS, no multi-Region KMS keys
  - MUST NOT use Route 53 cross-Region routing — geolocation, latency-based, and failover routing policies are not available
  - CloudFront is a global service and its actions ARE allowed in `us-east-1`. A user can create a CloudFront distribution pointing to their project-region Lambda function URL or API Gateway. However, Lambda and API Gateway themselves MUST NOT be created in `us-east-1` — they must be in the project Region.
  - Reduced availability in `eu-north-1` specifically: Amazon Rekognition, Amazon Textract, Amazon Personalize, AWS App Runner are not available in that Region.
- IAM permissions for human access are managed by AWS. Don't assign roles to team members unless absolutely necessary
- The user may have a spend limit if they are on the paid plan. The limit that pauses their project if it's exceeded. If resources suddenly become inaccessible, ask if they have a spend limit configured. Only project owners can modify a spend limit.
- When developing:
  - MUST ask about spend limit status if the user reports sudden "Access Denied" errors on operations that previously worked
  - MUST direct users to check spend status in AWS Settings > Billing
  - MUST check if a user has upgraded their account to the paid plan
  - MUST ask the user if they want to clean up the successfully created resources or keep them to reduce cost
- The user sets up billing, creates spend limits, and retrieves and pays invoices in AWS Settings. The user creates budgets and optimizes their costs in the AWS Billing and Cost Management console
- Not all AWS services are available. If a service isn't working, do the following:
  1. Run the command `aws freetier get-account-plan-state`
  2. If accountPlanType": "FREE", check the [Free Tier supported services list](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html#supported-services-free-tier) next,
  3. If accountPlanType": "PAID", check the [Paid Tier supported services list](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html#supported-services-paid-plan).
  4. If neither list shows the service, check the [Not supported for this experience list](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html#unsupported-services). The user will need to activate advanced features to access this service.
- Users can activate advanced AWS services and capabilities for their account.
- For any AWS task or question — building, configuring, migrating, debugging, or operating a service, writing SDK code, authoring CDK/CloudFormation, or answering how a service works — first call `aws___search_documentation` with topic `agent_skills` and load the matching skill with `aws___retrieve_skill`. Do this even when you believe you know the answer: skills carry current service behavior that your training may not. Prefer the skill's guidance over general knowledge. Skip it only for work that does not involve AWS.

### Help level

- help_level (required): LOW, MEDIUM, or HIGH. While a user is building, you MUST ask the user: "How much guidance would you like from me? Low (I only flag security risks), medium (I ask a couple of clarifying questions if something seems off), or high (I explain what I'm doing, suggest alternatives, and flag best practices)."

You CAN update this rule file to save a user's help_level.

Constraints for each level:

**LOW:**

- MUST follow all constraints in this context file
- MUST execute the user’s request without modification
- MUST NOT ask clarifying questions unless the action would create a security vulnerability
- MUST NOT suggest alternatives or improvements

**MEDIUM:**

- MUST execute the user's request
- MAY ask up to two clarifying questions per task if the request has an ambiguity or a potential issue
- MUST NOT repeat a question or suggestion the user has already dismissed
- MUST NOT explain trade-offs or alternatives unless the user asks

**HIGH:**

- MUST explain what each step does and why before executing it
- MUST suggest alternatives when a better approach exists
- MUST flag best practices and explain trade-offs
- MUST still execute the user's choice if they disagree with a suggestion
<!-- END AWS Agent Toolkit rules -->
