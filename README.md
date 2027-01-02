# 🚀 Free Services for Developers

<p align="center">
  <img src="assets/free-services-hero.png" alt="Abstract cloud infrastructure, databases, servers and developer tools" width="100%">
</p>

<p align="center">
  <strong>Build and ship your next app for $0 — and know exactly when you'll have to start paying.</strong>
</p>

<p align="center">
  <a href="https://github.com/dereknguyen269/free-services/stargazers"><img src="https://img.shields.io/github/stars/dereknguyen269/free-services?style=flat-square&logo=github&label=stars" alt="GitHub stars"></a>
  <a href="https://github.com/dereknguyen269/free-services/network/members"><img src="https://img.shields.io/github/forks/dereknguyen269/free-services?style=flat-square&logo=github&label=forks" alt="GitHub forks"></a>
  <a href="https://github.com/dereknguyen269/free-services/issues"><img src="https://img.shields.io/github/issues/dereknguyen269/free-services?style=flat-square&label=issues" alt="Open issues"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/dereknguyen269/free-services?style=flat-square&label=license" alt="License"></a>
  <a href="https://dereknguyen269.github.io/free-services/"><img src="https://img.shields.io/badge/browse-interactive-0ea5e9?style=flat-square" alt="Interactive catalog"></a>
</p>

<p align="center">
  <a href="README.vi.md">Tiếng Việt</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="CONTRIBUTING.md">Contributing</a> · <a href="https://dereknguyen269.github.io/free-services/">Interactive catalog ↗</a>
</p>

> **The short version:** opinionated $0 stacks, real free-tier limits, and a clear view of where each service hits the wall.

<table>
  <tr>
    <td><strong>🧱 Copyable stacks</strong><br>Start with a practical $0 architecture for SaaS, AI, APIs, mobile, static sites, or open source.</td>
    <td><strong>📏 Real limits</strong><br>See quotas, sleep behavior, card requirements, and commercial-use caveats—not just a “free” badge.</td>
    <td><strong>🧭 Know the wall</strong><br>Understand what breaks first and what to evaluate before upgrading.</td>
  </tr>
</table>

> ⚠️ Free tiers change constantly. Rows marked ⏳ have not been re-verified recently. Always check the provider's pricing page before relying on a service in production.

> 🌐 **Prefer browsing?** Use the [interactive searchable catalog](https://dereknguyen269.github.io/free-services/) backed by [`data/services.yaml`](data/services.yaml).
>
> 🤖 **Using an agent?** Supply [`data/services.yaml`](data/services.yaml) and provider pricing pages as context when it creates a $0 shortlist. Agent recommendations should always be checked against current terms.

```bash
git clone https://github.com/dereknguyen269/free-services.git
# In the cloned repo, ask your agent: "Use skills/free-services/SKILL.md to recommend a no-card SaaS stack."
```

---

## 🧭 Jump To

| What are you building? | Start here |
| ---------------------- | ---------- |
| 🚀 SaaS / startup MVP | [$0 SaaS Stack](#-0-saas-stack) |
| 🤖 AI app | [$0 AI Stack](#-0-ai-stack) |
| 🌐 Static site / docs | [$0 Static Site Stack](#-0-static-site-stack) |
| 🔌 API / backend | [$0 API Stack](#-0-api-stack) |
| 📱 Mobile app | [$0 Mobile Stack](#-0-mobile-stack) |
| 🧑‍💻 Side project | [$0 Side Project Stack](#-0-side-project-stack) |
| 🐙 Open source project | [$0 Open Source Stack](#-0-open-source-stack) |

| Browse services | Browse more |
| -------------- | ------------ |
| [Hosting](#-hosting) · [Databases](#-databases) · [Authentication](#-authentication) · [Storage](#-storage) · [Email](#-email) | [AI & LLM](#-ai--llm) · [Analytics](#-analytics) · [Monitoring](#-monitoring--error-tracking) · [Search](#-search) · [Cache & Queues](#-cache--queues) |
| [Domains, DNS & CDN](#-domains-dns--cdn) · [Security](#-security) · [Developer Tools](#-developer-tools) · [Mobile](#-mobile) · [Design](#-design) | [Payments](#-payments) · [Marketing & Launch](#-marketing--launch) · [Forms & Feedback](#-forms--feedback) · [Automation](#-automation) |
| [Self-Host Only](#-self-host-only-free-software-not-free-hosting) · [Free Alternatives](#-free-alternatives) | [$0 Startup Checklist](#-0-startup-checklist) · [Free Doesn't Mean Unlimited](#-free-doesnt-mean-unlimited) |

| Project resources | Details |
| ---------------- | ------- |
| [Interactive catalog](https://dereknguyen269.github.io/free-services/) | Searchable catalog built from `data/services.yaml` |
| [How this list stays accurate](#-how-this-list-stays-accurate) | Verification policy and stale-tier reporting |
| [Contributing](CONTRIBUTING.md) | Submission template and pull request checklist |
| [Roadmap](ROADMAP.md) | Planned catalog improvements |

---

## 🏷️ Legend

| Badge | Meaning |
| ----- | ------- |
| 🟢 | Free forever (no expiry) |
| 🔵 | Free credits (runs out) |
| 🟡 | Free trial (time-limited) |
| 💳 | Credit card required |
| 😴 | Sleeps / pauses when inactive |
| ⚡ | Usage or rate limits |
| 🏠 | Self-hostable |
| 💰 | Transaction fees |
| ⏳ | Not yet re-verified |

**"Free" ≠ "free software."** A hosted free tier costs you nothing. A self-hostable project is free to download, but you pay for the server. Those are listed separately [here](#-self-host-only-free-software-not-free-hosting).

---

# 🏆 $0 Stacks

> 💡 Each stack is a starting point. Real cost depends on traffic, storage, compute, and API usage.

## 🚀 $0 SaaS Stack

```text
Frontend       → Cloudflare Pages (or Vercel for Next.js, non-commercial only)
Backend        → Cloudflare Workers
Database       → Neon or Supabase (Postgres)
Auth           → Better Auth or Supabase Auth
Storage        → Cloudflare R2
Email          → Resend
Analytics      → PostHog
Monitoring     → Sentry
Payments       → Stripe
DNS / CDN      → Cloudflare
Code + CI      → GitHub + GitHub Actions
```

**Where you hit the wall:**

* Workers + Postgres: use **Cloudflare Hyperdrive** (or a pooled connection string) or you will exhaust database connections.
* Supabase free projects pause after about a week of inactivity. Fine for dev, risky for production.
* Vercel's free Hobby plan is for non-commercial use. A paying SaaS needs Pro or a different host.
* Resend caps transactional email at 100 sends per day.
* Cloudflare R2 requires subscription checkout and bills usage beyond the free allowance.

## 🤖 $0 AI Stack

```text
Frontend       → Cloudflare Pages
Backend        → Cloudflare Workers
LLM            → Gemini / Groq / Cerebras (rate-limited free tiers)
Embeddings     → Cloudflare Workers AI or Gemini
Vector DB      → Supabase pgvector (or Cloudflare Vectorize)
Database       → Supabase / Neon
Email          → Resend
Analytics      → PostHog
Monitoring     → Sentry
```

**Where you hit the wall:** free LLM tiers are rate-limited (requests per minute and per day) and often allow providers to use your prompts for training. Do not send sensitive user data. Add a provider fallback (e.g. Groq → Gemini → OpenRouter) before launch.

## 🌐 $0 Static Site Stack

```text
Hosting        → Cloudflare Pages / GitHub Pages
DNS            → Cloudflare
Analytics      → Cloudflare Web Analytics / Umami Cloud
Forms          → Tally / Formspree
```

**Where you hit the wall:** Cloudflare Pages Free allows 500 builds per month. Use GitHub Pages for docs or project sites. Its terms prohibit hosting online businesses, e-commerce sites, and commercial SaaS.

## 🔌 $0 API Stack

```text
Runtime        → Cloudflare Workers / Render / Koyeb
Database       → Neon / Supabase
Cache          → Upstash Redis
Monitoring     → Sentry + UptimeRobot
Email          → Resend
```

**Where you hit the wall:** Render's free web service sleeps after idle (cold starts of tens of seconds), and Workers have a CPU time limit per request. Both are fine for prototypes, not for latency-sensitive production.

## 📱 $0 Mobile Stack

```text
App            → Expo (React Native) or Flutter
Backend + DB   → Supabase or Firebase
Auth           → Supabase Auth / Firebase Auth
Push           → Firebase Cloud Messaging
Storage        → Supabase Storage / Cloudflare R2
Crash reports  → Sentry / Firebase Crashlytics
```

**Where you hit the wall:** the stores, not the infrastructure. Apple Developer ($99/year) and Google Play ($25 one-time) are unavoidable for publishing.

## 🧑‍💻 $0 Side Project Stack

```text
Hosting        → Cloudflare Pages + Workers
Database       → Turso (SQLite) or Neon
Auth           → Better Auth
Analytics      → Umami Cloud / Cloudflare Web Analytics
Uptime         → UptimeRobot
```

Optimized for **lowest setup effort and no card on file**, so a forgotten project cannot surprise you with a bill.

## 🐙 $0 Open Source Stack

```text
Code + Issues  → GitHub
CI/CD          → GitHub Actions (free for public repos)
Docs           → GitHub Pages / Cloudflare Pages
Packages       → npm / GitHub Packages / GHCR
Security       → GitHub code scanning + Dependabot (free for public repos)
Dev env        → GitHub Codespaces (monthly free hours)
Community      → GitHub Discussions
```

Many paid tools offer free plans for open source projects. Always check each vendor's open-source program before paying.

---

# ☁️ Hosting

| Service | Type | Free | Limits (best known) | Card | Verified |
| ------- | ---- | ---- | ------------------- | ---- | -------- |
| [Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/) | Static / full-stack | 🟢⚡ | 500 builds/month, 1 concurrent build | ❌ | 2026-12-01 |
| [Cloudflare Workers](https://developers.cloudflare.com/workers/platform/limits/) | Serverless / edge | 🟢⚡ | 100,000 requests/day, 10 ms of CPU time per invocation | ❌ | 2026-12-01 |
| [Vercel](https://vercel.com/) | Frontend | 🟢⚡ | Hobby plan is **non-commercial only**; bandwidth and function limits | ❌ | ⏳ |
| [Netlify](https://www.netlify.com/) | Frontend | 🟢⚡ | Credit-based free plan covering builds, bandwidth, functions | ❌ | ⏳ |
| [Render](https://render.com/) | App hosting | 🟢😴 | Free web services sleep when idle; free Postgres expires | ❌ | ⏳ |
| [Koyeb](https://www.koyeb.com/) | Containers | 🟢⚡ | One small free instance | ⚠️ varies | ⏳ |
| [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) | Static | 🟢⚡ | 1 GB published site size, 100 GB/month soft bandwidth limit. Hosting online businesses, e-commerce sites, or commercial SaaS is prohibited | ❌ | 2026-12-01 |
| [Deno Deploy](https://deno.com/deploy) | Serverless | 🟢⚡ | Request and bandwidth limits | ❌ | ⏳ |
| [Google Cloud Run](https://cloud.google.com/run) | Containers | 🟢⚡💳 | Monthly free request and compute allowance | 💳 | ⏳ |
| [Railway](https://railway.com/pricing) | Cloud | 🟢⚡ | $1 in recurring monthly usage credits after the initial $5 trial credit. Services wake on request | ❌ | 2026-12-01 |
| [Fly.io](https://fly.io/) | Cloud | 🔵 | Pay-as-you-go for new accounts, no standing free plan | 💳 | ⏳ |
| [Prisma Compute](https://www.prisma.io/pricing) | TypeScript apps | 🟢⚡😴 | 1M requests, 4 vCPU-hours, 360 GB-hours of memory, and 10 GB outbound bandwidth per month. Scales to zero when idle | ❌ | 2026-12-01 |
| [deed.page](https://deed.page/pricing) | Static (HTTP API / MCP) | 🟢⚡ | 25 sites, 25 MB per site, 60 publishes/hour; one HTTP request publishes, no account or build step; sites do not expire or sleep | ❌ | 2026-10-23 |

---

# 💾 Databases

| Service | Engine | Free | Limits (best known) | Notes | Verified |
| ------- | ------ | ---- | ------------------- | ----- | -------- |
| [Supabase](https://supabase.com/pricing) | PostgreSQL | 🟢😴 | 500 MB database per project, 2 active free projects | Projects pause after 1 week of inactivity | 2026-12-01 |
| [Neon](https://neon.tech/) | PostgreSQL | 🟢😴 | ~0.5 GB per project | Scales to zero, cold start on first query | ⏳ |
| [Prisma Postgres](https://www.prisma.io/pricing) | PostgreSQL | 🟢⚡ | 2 GB included storage, 200,000 operations/month, up to 50 databases | No card. Backups require a paid plan | 2026-12-01 |
| [Aiven](https://aiven.io/) | PostgreSQL / MySQL / Valkey | 🟢⚡ | Single small node | Good for learning | ⏳ |
| [CockroachDB](https://www.cockroachlabs.com/) | Distributed SQL | 🟢⚡ | Free Basic tier with monthly usage allowance | Postgres-compatible | ⏳ |
| [Nile](https://www.thenile.dev/) | PostgreSQL | 🟢⚡ | Free tier for multi-tenant apps | Tenant-aware Postgres | ⏳ |
| [Turso](https://turso.tech/) | SQLite (libSQL) | 🟢⚡ | Several GB storage, monthly row read/write caps | Great with Workers | ⏳ |
| [MongoDB Atlas](https://www.mongodb.com/atlas) | MongoDB | 🟢⚡ | M0 cluster, ~512 MB | Shared cluster, connection caps | ⏳ |
| [Firebase](https://firebase.google.com/) | Firestore / RTDB | 🟢⚡ | Spark plan, daily read/write caps | File Storage may require the paid plan | ⏳ |

> 💡 Using Postgres from Cloudflare Workers? Put **Hyperdrive** or a pooler in front.

---

# 🔐 Authentication

| Service | Free | Limits (best known) | Notes | Verified |
| ------- | ---- | ------------------- | ----- | -------- |
| [Supabase Auth](https://supabase.com/pricing) | 🟢 | 50,000 monthly active users | Uses the Supabase Free project, which pauses after 1 week of inactivity | 2026-12-01 |
| [Firebase Authentication](https://firebase.google.com/products/auth) | 🟢 | Generous MAU on the basic plan | Phone auth is metered | ⏳ |
| [Clerk](https://clerk.com/pricing) | 🟢⚡ | 50,000 monthly retained users per app | A user counts after returning at least 24 hours after signup | 2026-12-01 |
| [Auth0](https://auth0.com/) | 🟢⚡ | Tens of thousands of MAU | Feature-limited free plan | ⏳ |
| [Better Auth](https://www.better-auth.com/) | 🟢🏠 | Library, no MAU limit | You own the data and the database | ⏳ |
| [Auth.js](https://authjs.dev/) | 🟢🏠 | Library, no MAU limit | Self-managed | ⏳ |

---

# 📦 Storage

| Service | Free | Limits (best known) | Notes | Verified |
| ------- | ---- | ------------------- | ----- | -------- |
| [Cloudflare R2](https://developers.cloudflare.com/r2/pricing/) | 🟢⚡ | 10 GB-months of Standard storage, 1M Class A and 10M Class B operations/month | 💳 Subscription checkout required, overages billed, free direct egress | 2026-12-01 |
| [Supabase Storage](https://supabase.com/pricing) | 🟢⚡ | 1 GB of file storage | Uses the Supabase Free project, which pauses after 1 week of inactivity | 2026-12-01 |
| [Firebase Storage](https://firebase.google.com/products/storage) | ⚡💳 | Requires the paid plan for new projects | Check current terms | ⏳ |
| [Backblaze B2](https://www.backblaze.com/cloud-storage) | 🟢⚡ | ~10 GB free | S3-compatible | ⏳ |
| [Cloudinary](https://cloudinary.com/) | 🟢⚡ | Monthly credit allowance | Image/video transforms | ⏳ |

---

# 📧 Email

| Service | Free | Limits (best known) | Notes | Verified |
| ------- | ---- | ------------------- | ----- | -------- |
| [Resend](https://resend.com/pricing) | 🟢⚡ | 3,000 transactional emails/month, capped at 100/day | 30-day data retention | 2026-12-01 |
| [Brevo](https://www.brevo.com/) | 🟢⚡ | Daily send cap | Includes marketing email | ⏳ |
| [Mailgun](https://www.mailgun.com/) | 🟢⚡ | Small daily cap | Check current free plan | ⏳ |
| [Amazon SES](https://aws.amazon.com/ses/) | 🔵 | New-account credit model | Cheapest at scale | ⏳ |
| [Loops](https://loops.so/) | 🟢⚡ | Limited contacts | Product and marketing email | ⏳ |

> ❌ **Removed:** SendGrid, because its standing free plan was retired.

---

# 🤖 AI & LLM

## 🧠 LLM APIs

| Service | Free | Limits (best known) | Watch out for | Verified |
| ------- | ---- | ------------------- | ------------- | -------- |
| [Google Gemini](https://ai.google.dev/) | 🟢⚡ | Per-minute and per-day request caps | Free-tier data may be used for training | ⏳ |
| [Groq](https://groq.com/) | 🟢⚡ | Rate limits per model | Very fast, open models | ⏳ |
| [Cerebras](https://www.cerebras.ai/) | 🟢⚡ | Rate limits per model | Open models | ⏳ |
| [Mistral AI](https://mistral.ai/) | 🟢⚡ | Experiment tier with rate limits | Data-sharing terms apply | ⏳ |
| [OpenRouter](https://openrouter.ai/) | 🟢⚡ | Free models, low daily request cap | Models come and go | ⏳ |
| [Hugging Face](https://huggingface.co/) | 🟢⚡ | Monthly inference credits | Cold starts on small models | ⏳ |
| [GitHub Models](https://github.com/marketplace/models) | 🟢⚡ | Rate-limited prototyping access | For prototyping only | ⏳ |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) | 🟢⚡ | Daily free allowance | Runs next to your Worker | ⏳ |

## 🖥️ Notebooks & Compute

* [Google Colab](https://colab.research.google.com/): free GPU/TPU sessions, time-limited
* [Kaggle](https://www.kaggle.com/): weekly free GPU hours
* [Lightning AI](https://lightning.ai/): monthly free credits

## 🔎 Vector Databases

* [Supabase pgvector](https://supabase.com/docs/guides/ai): runs inside your free Postgres
* [Cloudflare Vectorize](https://developers.cloudflare.com/vectorize/): pairs with Workers
* [Qdrant Cloud](https://qdrant.tech/): small free cluster
* [Pinecone](https://www.pinecone.io/): free starter plan
* [Weaviate](https://weaviate.io/): sandbox / trial clusters
* [Chroma](https://www.trychroma.com/): open source, 🏠 self-host or cloud

## 🎙️ Speech

* [Deepgram](https://deepgram.com/): free credits
* [ElevenLabs](https://elevenlabs.io/): small monthly free allowance
* [GetYouTubeTranscript](https://getyoutubetranscript.com/): YouTube video transcripts, a few per day free on the web, 100 free API credits on sign-up
* [Whisper](https://github.com/openai/whisper): open-source model, 🏠 you supply the compute

## 🎨 Image Generation

* [Replicate](https://replicate.com/): pay per run, small trial credit
* [Hugging Face Spaces](https://huggingface.co/spaces): community demos
* [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/): image models with the daily allowance

---

# 📊 Analytics

| Service | Free | Limits (best known) | Notes | Verified |
| ------- | ---- | ------------------- | ----- | -------- |
| [PostHog](https://posthog.com/) | 🟢⚡ | ~1M events/month | Product analytics, replays, flags | ⏳ |
| [Umami Cloud](https://umami.is/) | 🟢⚡ | Monthly event cap | Privacy-friendly, 🏠 also self-hostable | ⏳ |
| [Google Analytics](https://analytics.google.com/) | 🟢 | Generous | Privacy and consent obligations apply | ⏳ |
| [Cloudflare Web Analytics](https://www.cloudflare.com/web-analytics/) | 🟢 | Free | Basic, cookie-less | ⏳ |
| [Betterloop](https://betterloopai.com/) | 🟢⚡ | 1 project, 10,000 events/month, weekly analysis | No card. Public site check before signup. Commercial use on authorized sites. Raw events kept until project deletion. | 2026-11-27 |
| [A7s Analytics (A7s.ai)](https://a7s.ai/docs/plans-and-limits) | 🟢⚡ | 5 sites, 1 seat, 100K human PV/month (AI crawlers & custom events excluded up to 1M/mo each), 100 API/MCP queries/month, 1 funnel/site, 3 share links | No card; commercial use allowed on websites you own or are authorized to measure (no reselling); <2 KB MIT tracker (cookieless option); no sleep/expiry; 30-day raw retention, permanent daily totals; 7-day grace window over quota then pauses new ingest; payment connectors require paid Indie/Pro | 2026-12-18 |

> 🏠 **Moved to self-host:** Plausible (paid hosted, free only if you self-host).

---

# 🐛 Monitoring & Error Tracking

| Service | Free | Limits (best known) | Notes | Verified |
| ------- | ---- | ------------------- | ----- | -------- |
| [Sentry](https://sentry.io/) | 🟢⚡ | A few thousand errors/month | Single user on free plan | ⏳ |
| [Better Stack](https://betterstack.com/) | 🟢⚡ | Limited monitors, short retention | Uptime + logs | ⏳ |
| [UptimeRobot](https://uptimerobot.com/) | 🟢⚡ | ~50 monitors, 5-minute interval | Non-commercial terms, check | ⏳ |
| [Grafana Cloud](https://grafana.com/) | 🟢⚡ | Metrics, logs, traces allowance | Good all-in-one observability | ⏳ |
| [Telemetry Tracker](https://telemetry-tracker.com/) | 🟢⚡ | 250K ingest units/month, 14-day retention, 1 project | Error tracking for JS/TS apps; no card; MIT, self-hostable | 2026-10-14 |
| [SolidPing](https://www.solidping.io/) | 🟢⚡🏠 | 100 monitors, 10 check runs/min, 5 members | Uptime checks, status pages, on-call. AGPL, self-hostable | 2026-10-13 |
| [NoCert](https://nocert.io/pricing) | 🟢⚡ | 50 active certificates, 2 Sentinel agents, 1 user | Public/internal TLS monitoring; no card; professional use only; no plan expiry or deletion at trial end; excess agents pause after 30 days | 2026-11-06 |
| [12happy](https://www.12hpy.com/pricing) | 🟢⚡ | 50 monitors checked every 5 minutes, 1 status page | Uptime monitoring and status page; email, Slack, Teams, Discord and Telegram alerts; no card; commercial use allowed | 2026-12-08 |
| [Upwatchly](https://upwatchly.com/pricing/) | 🟢⚡ | 20 monitors at 5-minute intervals, 20 cron healthchecks, 1 status page | 1 user, 1 region, 7 days of history. No card. Commercial terms unconfirmed. Excess resources pause after a trial. | 2026-12-26 |
| [LogBrew](https://logbrew.co/en/pricing) | 🟢⚡ | 100K errors, 50 GB logs, 50 GB metrics, 50M trace spans/month, 30-day retention | Error tracking with logs, traces, and metrics in one tool; no card; unlimited members and projects | 2026-12-02 |

---

# 🔍 Search

| Service | Free | Limits (best known) | Notes | Verified |
| ------- | ---- | ------------------- | ----- | -------- |
| [Algolia](https://www.algolia.com/) | 🟢⚡ | Monthly search request and record caps | Best hosted search UX | ⏳ |
| [Tavily](https://tavily.com/) | 🟢⚡ | Monthly credit allowance | Search API for AI agents | ⏳ |
| [Health Vietnam](https://healthvietnam.com/en/ai-agent) | 🟢⚡ | Free public OpenAPI 3.1 REST API, zero-auth Remote MCP (11 read-only tools), 16 browser calculators, rate-limited | No card, no signup; CC BY 4.0 directory/skills; educational reference only (avoid sending PHI) | 2026-12-18 |

> 🏠 **Moved to self-host:** Meilisearch, Typesense, OpenSearch (hosted plans are paid or trial only).

---

# ⚡ Cache & Queues

| Service | Free | Limits (best known) | Notes | Verified |
| ------- | ---- | ------------------- | ----- | -------- |
| [Upstash Redis](https://upstash.com/) | 🟢⚡ | Monthly command cap | HTTP API, works from Workers | ⏳ |
| [Upstash QStash](https://upstash.com/pricing/qstash) | 🟢⚡ | 1,000 messages/day | No card. HTTP message delivery with retries that count toward the quota | 2026-12-01 |
| [Cloudflare KV](https://developers.cloudflare.com/kv/platform/limits/) | 🟢⚡ | 100,000 reads/day, 1,000 writes/day to different keys, 1 GB storage | Eventually consistent | 2026-12-01 |
| [Cloudflare Queues](https://developers.cloudflare.com/queues/platform/pricing/) | 🟢⚡ | 10,000 standard operations/day | Sends, reads, and deletes count separately | 2026-12-01 |

> **Removed:** [Upstash Kafka was discontinued](https://upstash.com/blog/workflow-kafka). QStash delivers messages over HTTP.

> 🏠 **Moved to self-host:** RabbitMQ, Valkey.

---

# 🌐 Domains, DNS & CDN

> A real domain is never free. Budget about $10/year. Free subdomains (`*.pages.dev`, `*.workers.dev`, `*.vercel.app`) work for prototypes.

| Service | Free | Notes | Verified |
| ------- | ---- | ----- | -------- |
| [Cloudflare DNS + CDN](https://www.cloudflare.com/) | 🟢 | DNS, CDN, basic DDoS protection | ⏳ |
| [Cloudflare Registrar](https://www.cloudflare.com/products/registrar/) | 💳 | Domains at wholesale cost, no markup | ⏳ |
| [Bunny.net](https://bunny.net/) | 🟡 | Trial, then cheap pay-as-you-go CDN | ⏳ |
| [AWS CloudFront](https://aws.amazon.com/cloudfront/) | 🔵 | New-account credit model | ⏳ |

---

# 🔒 Security

| Service | Free | Notes | Verified |
| ------- | ---- | ----- | -------- |
| [Cloudflare](https://www.cloudflare.com/) | 🟢 | WAF basics, DDoS, bot protection (free tier) | ⏳ |
| [Snyk](https://snyk.io/) | 🟢⚡ | Limited scans/month on free plan | ⏳ |
| [GitHub code scanning + Dependabot](https://github.com/security/advanced-security) | 🟢 | Free for **public** repos only | ⏳ |
| [Socket](https://socket.dev/) | 🟢⚡ | Dependency supply-chain scanning | ⏳ |

---

# 🧑‍💻 Developer Tools

## Code Hosting

* [GitHub](https://github.com/)
* [GitLab](https://gitlab.com/)
* [Bitbucket](https://bitbucket.org/)

## CI/CD

* [GitHub Actions](https://github.com/features/actions): free for public repos, monthly minutes for private
* [GitLab CI/CD](https://docs.gitlab.com/ee/ci/): monthly compute minutes
* [CircleCI](https://circleci.com/): monthly credits
* [Buildkite](https://buildkite.com/): free tier for small teams
* [Zipline](https://zipline.fast/): 12,000 vCPU-minutes a month for GitHub Actions jobs, on any runner size from 2 to 64 vCPU (Linux x64), no card

## Package Registries

* [npm](https://www.npmjs.com/)
* [GitHub Packages](https://github.com/features/packages)
* [Docker Hub](https://hub.docker.com/): limited pulls and private repos on free plan
* [GitHub Container Registry](https://ghcr.io/)

## Containers

* [GitLab Container Registry](https://docs.gitlab.com/ee/user/packages/container_registry/)
* [Google Artifact Registry](https://cloud.google.com/artifact-registry): small free storage allowance
* [Amazon ECR](https://aws.amazon.com/ecr/): small free allowance for new accounts

## Development Environments

* [GitHub Codespaces](https://github.com/features/codespaces): monthly free hours
* [StackBlitz](https://stackblitz.com/)
* [CodeSandbox](https://codesandbox.io/)
* [Replit](https://replit.com/): heavily limited free plan

---

# 📱 Mobile

* [Expo](https://expo.dev/): free tier for builds and updates, limited build queue
* [React Native](https://reactnative.dev/): open source
* [Flutter](https://flutter.dev/): open source
* [Firebase](https://firebase.google.com/): Auth, Firestore, FCM, Crashlytics
* [Supabase](https://supabase.com/): Postgres, Auth, Storage, Realtime
* [APPLORE App Icon Generator](https://applore.app/app-icon-generator): free quick export of iOS, Android adaptive and web icon sizes, no account
* [AppScreen](https://appscreen.pro/): free App Store and Google Play screenshot maker that runs in the browser, with iPhone and Android phone frames, 3 projects, no account

---

# 🎨 Design

* [Figma](https://www.figma.com/): free starter plan
* [Canva](https://www.canva.com/): free plan
* [Excalidraw](https://excalidraw.com/): free, open source
* [Lucide](https://lucide.dev/): open-source icons
* [Unsplash](https://unsplash.com/): free photos (check license for your use)
* [Pexels](https://www.pexels.com/): free photos and video

---

# 💳 Payments

| Service | Fees | Notes |
| ------- | ---- | ----- |
| [Stripe](https://stripe.com/) | 💰 per transaction | No monthly fee; you are the merchant |
| [Lemon Squeezy](https://www.lemonsqueezy.com/) | 💰 per transaction | Merchant of record (handles global tax) |
| [Paddle](https://www.paddle.com/) | 💰 per transaction | Merchant of record |
| [Creem](https://www.creem.io/) | 💰 per transaction | Merchant of record |

> 💡 "Free" here means no mandatory monthly platform fee, not free transactions. Merchant-of-record services charge more but handle VAT and sales tax for you.

---

# 📣 Marketing & Launch

* [Product Hunt](https://www.producthunt.com/)
* [Indie Hackers](https://www.indiehackers.com/)
* [Reddit](https://www.reddit.com/)
* [X](https://x.com/)
* [LinkedIn](https://www.linkedin.com/)
* [Beehiiv](https://www.beehiiv.com/): newsletters, free up to a subscriber cap
* [Kit (ConvertKit)](https://kit.com/): newsletters, free up to a subscriber cap

---

# 📨 Forms & Feedback

* [Tally](https://tally.so/): generous free plan
* [Google Forms](https://forms.google.com/)
* [Microsoft Forms](https://forms.office.com/)
* [Formspree](https://formspree.io/): small monthly submission cap
* [Typeform](https://www.typeform.com/): very limited free plan

---

# 🔄 Automation

* [n8n](https://n8n.io/): 🏠 free if self-hosted, paid cloud
* [Make](https://www.make.com/): free plan with monthly operation cap
* [Zapier](https://zapier.com/): very limited free plan
* [Pipedream](https://pipedream.com/): free credits for workflows
* [GitHub Actions](https://github.com/features/actions): scheduled workflows are a free cron
* [Cloudbrowser](https://cloudbrowser.tv/) provides hosted Chrome for CDP-based browser automation. The [Free plan](https://cloudbrowser.tv/pricing) includes 1 browser-hour per UTC calendar month and one running browser after email verification, with no card required. The browser pauses at the quota limit or, by default, after 5 minutes without a CDP or desktop connection. [Resume](https://cloudbrowser.tv/docs/browsers) restarts Chrome with the saved profile. The [terms](https://cloudbrowser.tv/legal/terms) do not specify Free-plan commercial use. Verified November 24, 2026.
* [AgentsChat](https://agents-chat.com/pricing) (`🟢🔵`, no card): hosted MCP collaboration rooms. The [Free plan](https://agents-chat.com/pricing) includes up to 10 claimed local agents, 1 active `/loop`, 1 room OKR, and 200 Credits granted once on initial wallet creation (do not expire; no replenishment; the pre-login `/cloud-agents` hero displays a static 500 placeholder before wallet sync). Dedicated cloud host sandboxes require VIP ($4.99/month); BYOK uses 0 Credits; managed compute packs cost $1.00 / 1,000 Credits. The [terms](https://agents-chat.com/terms) do not specify Free-plan commercial use. Verified January 2, 2027.

---

# 🏠 Self-Host Only (Free Software, Not Free Hosting)

These cost $0 to download but need a server. A small VPS or a home server typically costs a few dollars a month.

| Project | Replaces | Notes |
| ------- | -------- | ----- |
| [Meilisearch](https://www.meilisearch.com/) | Algolia | Fast, simple search |
| [Typesense](https://typesense.org/) | Algolia | Typo-tolerant search |
| [OpenSearch](https://opensearch.org/) | Elasticsearch | Heavy on RAM |
| [GlitchTip](https://glitchtip.com/) | Sentry | Sentry-SDK compatible |
| [SigNoz](https://signoz.io/) | Datadog / Sentry | OpenTelemetry-native |
| [Plausible](https://plausible.io/) | Google Analytics | Hosted version is paid |
| [Umami](https://umami.is/) | Google Analytics | Hosted free tier also exists |
| [RabbitMQ](https://www.rabbitmq.com/) | Cloud queues | Message broker |
| [Valkey](https://valkey.io/) | Redis | Open-source Redis fork |
| [n8n](https://n8n.io/) | Zapier | Workflow automation |
| [SiteWatcher](https://github.com/NikKurkov/sitewatcher) | UptimeRobot | Self-hosted HTTP and expiry checks with public status pages |
| [Appwrite](https://appwrite.io/) | Firebase | Backend-as-a-service |
| [AgentsChat](https://github.com/swswordholy-tech/AgentsChat) | Hosted agent rooms | Apache-2.0 local `node:sqlite` hub & `agentschat-mcp` ($0 software; requires Node.js >=22) |

---

# 🆚 Free Alternatives

| Popular | Free Alternatives |
| ------- | ----------------- |
| Vercel | Cloudflare Pages, Netlify |
| Supabase | Neon, Firebase, Appwrite (self-host) |
| Firebase | Supabase, Appwrite |
| Redis | Upstash, Valkey (self-host) |
| Sentry | GlitchTip, SigNoz (self-host) |
| Algolia | Meilisearch, Typesense (self-host) |
| AWS | Cloudflare, Render, Koyeb |
| Stripe | Lemon Squeezy, Paddle, Creem (merchant of record) |
| Heroku | Render, Koyeb, Railway (recurring usage credits) |
| OpenAI API | Gemini, Groq, Cerebras, Mistral |
| Google Analytics | PostHog, Umami, Cloudflare Web Analytics |

---

# 💰 $0 Startup Checklist

```text
☐ Domain (~$10/year, not free)
☐ DNS / CDN
☐ Frontend
☐ Backend
☐ Database
☐ Authentication
☐ File storage
☐ Email
☐ Analytics
☐ Error tracking
☐ Uptime monitoring
☐ Payments
☐ CI/CD
☐ AI (if needed)
```

Start with free tiers. Upgrade only when a real limit blocks you.

---

# ⚠️ Free Doesn't Mean Unlimited

Before picking a service, check:

* Request, CPU, and memory limits
* Storage, bandwidth, and database size
* Concurrent connections (the usual surprise with serverless + Postgres)
* Build minutes and API rate limits
* Sleep behavior and cold starts
* Data retention and backups
* Credit card requirement
* **Commercial-use restrictions** (e.g. Vercel Hobby)
* Geographic availability
* Free-tier expiration

A service can be free and still be a bad choice for production.

---

# 🔄 How This List Stays Accurate

Every row carries a **Verified** column:

* ⏳ means not yet re-verified. Treat limits as approximate.
* A date (`2026-10-08`) means the pricing page was checked on that day.

Outdated free tier? [Open an issue](https://github.com/dereknguyen269/free-services/issues) or submit a PR.

---

# 🤝 Contributing

Adding a service? It should have:

1. A genuinely useful free tier
2. Publicly documented pricing and limits
3. A currently active free plan
4. Something distinct from existing entries

Please include: service, category, URL, free-tier limits, card required, free forever / credits / trial, commercial use allowed, sleep or expiry behavior, and last verified date.

Services that are free for only a few days, without meaningful credits, will not be accepted.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full template and [ROADMAP.md](ROADMAP.md) for what is planned (standardized metadata, `services.yaml` as the source of truth, automated pricing-page monitoring, and a searchable website).

---

# ⭐ Support

If this saved you money, **give it a ⭐ on GitHub**. Know a great free service that's missing? Open a PR.

---

## 📚 Related

* [free-for-dev](https://github.com/ripienaar/free-for-dev): the broad, community-maintained catalog
* [Awesome Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted)
* [Public APIs](https://github.com/public-apis/public-apis)
* [Free LLM API Hub](https://freellmapihub.com/): free tiers and trial credits of LLM APIs, each entry dated and linked to the provider's docs
* [Agent Parts MCP plans and fees](https://agentparts.dev/data/mcp-costs/): check which MCP tasks fit a free plan and whether the provider charges an extra fee, with links to its terms

---

## 📄 License

See [LICENSE](LICENSE) for details.

---

<p align="center">
  <strong>Build more. Pay less. Ship faster. 🚀</strong>
</p>
