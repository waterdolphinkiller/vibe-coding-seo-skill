# Vibe Coding SEO Skill — Free Vibe Coding SEO Tool & Lovable SEO Fix

**The free, zero-dependency vibe coding SEO tool for GitHub Pages, Lovable, Bolt.new, Cursor, and Claude Code.** Audit 18 technical SEO & AI-search blockers, copy a UI-locked **Lovable SEO prompt**, or auto-fix **Bolt.new SEO** and exported Vite/Next.js SPAs without paying for prerender SaaS.

[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](#cli-quickstart-zero-dependencies)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen.svg)](#cli-quickstart-zero-dependencies)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Live X-Ray Tool](https://img.shields.io/badge/GitHub%20Pages-Live%20X--Ray%20Tool-D4381C.svg)](https://waterdolphinkiller.github.io/vibe-coding-seo-skill/)

### 1. Install as an AI Agent Skill (Claude Code · Cursor · Codex · Gemini CLI)

```bash
npx skills add waterdolphinkiller/vibe-coding-seo-skill
```

### 2. Online X-Ray Workbench & Repository

- **Live Crawler X-Ray & Prompt Kit**: https://waterdolphinkiller.github.io/vibe-coding-seo-skill/
- **Repository**: https://github.com/waterdolphinkiller/vibe-coding-seo-skill
- **License**: MIT · **Runtime**: Python 3.8+ (standard library only, Windows / macOS / Linux)

| Capability | `vibe-coding-seo-skill` (Free) | Paid SEO / Prerender SaaS (`$49–$299/mo`) | Manual Config |
| --- | --- | --- | --- |
| **Lovable / Bolt.new / Cursor / GitHub Pages Support** | Native auto-detect + Claude Code Skill + zero-install prompts | Generic crawl reports; no UI-locked AI prompts | Hours of trial & error per stack |
| **Live Googlebot, GPTBot & PerplexityBot Probe** | Built-in CLI + browser X-Ray (visible words + WAF 403) | Paid tier only; often misses AI bot WAF blocks | Manual `curl` + regex scripts |
| **Canonical & Soft 404 Auto-Fix** | Deterministic safe `_redirects`, `404.html`, `SeoHead.tsx` | Alerts only; never patches your repo | Easy to break subpage canonicals |
| **Price & Setup** | `$0` MIT · Python stdlib only (0 `pip install`) | Recurring monthly billing + API keys / DNS proxy | High engineering time cost |

<p align="center">
  <img src="assets/before-after-terminal.svg" alt="Before and After Vibe Coding SEO Skill Terminal Audit" width="100%" />
</p>

---

## Fix "Lovable Site Not Showing Up on Google" (Empty `<div id="root"></div>` SPA Shell)

Legacy **Lovable** apps built on Vite + React ship an empty `<div id="root"></div>` shell. When you export a Lovable repo to Vercel, Netlify, Cloudflare Pages, or **GitHub Pages**, Lovable's hosted prerendering disappears immediately—leaving Googlebot and AI crawlers with 0 visible words.

**How `vibe-coding-seo-skill` fixes it:**
- Detects empty SPA shells (`EMPTY_SPA_SHELL`) and checks real visible word counts via `--check-live`.
- Provides the drop-in [`assets/prerender-vite.mjs`](assets/prerender-vite.mjs) postbuild script to emit real static HTML for every public route.
- Supports both legacy Vite SPAs and Lovable's 2026 **TanStack Start SSR** (`src/routes/`) projects.

## Fix "Bolt.new SEO" HashRouter, onClick Navigation & Boilerplate Titles

Apps generated in **Bolt.new**, **Cursor**, or Replit frequently ship with `Vite + React + TS` titles, `HashRouter` (`/#/pricing`), and `<div onClick={() => navigate('/pricing')}>` links that Googlebot cannot follow.

**How `vibe-coding-seo-skill` fixes it:**
- Flags `HASH_ROUTER_TRAP`, `NON_CRAWLABLE_NAV`, and `DEFAULT_BOILERPLATE_META` in one scan.
- Supplies a UI-locked prompt and drop-in [`assets/SeoHead.tsx`](assets/SeoHead.tsx) component to migrate to `BrowserRouter`, real `<Link>` / `<a href>` anchors, and unique per-route `<title>`, `<meta description>`, and 1200×630 Open Graph cards.

## Fix "Duplicate Without User-Selected Canonical" on Multi-Route SPAs

A common DIY mistake is hardcoding `<link rel="canonical" href="https://yourdomain.com/">` inside a shared, un-prerendered SPA `index.html`. That tells Google every subpage (`/pricing`, `/blog`, `/docs`) is a duplicate of your homepage—silently de-indexing your entire site.

**How `vibe-coding-seo-skill` fixes it:**
- Detects dangerous shared homepage canonicals in multi-route SPAs (`CANONICAL_TAG`) and never injects one blindly during `--fix`.
- Injects per-route self-referencing canonicals via [`assets/SeoHead.tsx`](assets/SeoHead.tsx) paired with static prerendering or SSR.

## Fix "Soft 404" (HTTP 200 on Missing Routes) on Netlify, Cloudflare & GitHub Pages

Wildcard SPA rules like `/* /index.html 200` cause missing URLs (`/typo-page`) to return `HTTP 200 OK`, triggering Google Search Console **Soft 404** penalties and wasting crawl budget.

**How `vibe-coding-seo-skill` fixes it:**
- Replaces wildcard catch-alls with a **strict known-route manifest** in `public/_redirects` plus a dedicated `public/404.html` (`<meta name="robots" content="noindex, follow">`) so unknown paths return a real `HTTP 404`.
- Verifies live `/__vibe_seo_404_check__` status codes in both the Python CLI and the [live browser X-Ray](https://waterdolphinkiller.github.io/vibe-coding-seo-skill/).

## Fix "ChatGPT & Perplexity Cannot Cite My Site" (GPTBot / PerplexityBot WAF 403)

Even when Googlebot indexes your site, **ChatGPT Search (`GPTBot` / `OAI-SearchBot`)** and **Perplexity (`PerplexityBot`)** rarely execute heavy client-side JS and are frequently blocked silently by Cloudflare `HTTP 403` / `cf-mitigated` WAF challenges.

**How `vibe-coding-seo-skill` fixes it:**
- Probes your live URL simultaneously as `Browser`, `Googlebot`, `GPTBot`, `PerplexityBot`, and `Twitterbot`, reporting raw visible word counts and WAF 403 headers.
- Generates a clean 2026 `public/robots.txt` and `public/llms.txt` (`LLMS_TXT_AI_READINESS`) so AI answer engines can discover and cite your pages.

---

## Zero-Install Lovable SEO Prompt & Bolt.new Fix Prompt

Do not want to install anything? Copy this **UI-locked prompt** straight into **Lovable**, **Bolt.new**, **v0**, or **Cursor** (replace `https://YOURDOMAIN.COM`):

```text
Do NOT change any visual design, layout, colors, or copy styling.

Apply these technical SEO & AI-search fixes for production domain https://YOURDOMAIN.COM:
1. Routing: Ensure react-router-dom uses BrowserRouter (not HashRouter). Replace any clickable <div> or <button> that calls navigate() for public page navigation with real <Link to="..."> or <a href="..."> elements.
2. Per-route metadata: Create a reusable <SeoHead title description path noindex /> component that updates document.title, meta description, self-referencing link[rel="canonical"], og:title, og:description, og:url, and meta[name="robots"] on every route. Do NOT hardcode a homepage canonical in shared un-prerendered index.html.
3. Strict 404 / Soft 404 fix: On the catch-all NotFound ("*") page, render <SeoHead title="Page Not Found" description="This page does not exist." noindex={true} />. Generate strict known-route rewrites in public/_redirects plus public/404.html (avoid wildcard /* /index.html 200).
4. Crawler files in public/:
   - Create public/robots.txt allowing Googlebot, GPTBot, OAI-SearchBot, PerplexityBot, and ClaudeBot with Sitemap: https://YOURDOMAIN.COM/sitemap.xml.
   - Create public/sitemap.xml listing all public static routes with absolute https://YOURDOMAIN.COM URLs (exclude /login, /admin, /dashboard, and *).
   - Create public/llms.txt summarizing the product, key pages, and canonical URLs for AI search engines.
5. index.html: Replace any boilerplate title or placeholder og:image with a real 1200x630 Open Graph + Twitter Card image and a WebSite JSON-LD script.
```

Need prompts for **Exported Vite Prerendering**, **v0 / Next.js App Router**, or **Post-Redesign Regression Guard**? See [`references/vibe-seo-prompts.md`](references/vibe-seo-prompts.md) or use the interactive X-Ray tool on our [GitHub Pages site](https://waterdolphinkiller.github.io/vibe-coding-seo-skill/).

---

## CLI Quickstart (Zero Dependencies)

Requires only Python 3.8+ standard library (zero `pip install`; works on Windows, macOS, and Linux).

```bash
git clone https://github.com/waterdolphinkiller/vibe-coding-seo-skill.git

# 1. Audit your vibe-coded project (auto-detects Lovable, Bolt, v0/Next.js, TanStack Start, Vite)
python3 vibe-coding-seo-skill/scripts/vibe_seo.py --root ./my-app

# 2. Preview deterministic auto-fixes safely
python3 vibe-coding-seo-skill/scripts/vibe_seo.py --root ./my-app --base-url https://yourdomain.com --fix --dry-run

# 3. Apply safe fixes (robots.txt, sitemap.xml, llms.txt, strict _redirects + 404.html, index.html OG/JSON-LD)
python3 vibe-coding-seo-skill/scripts/vibe_seo.py --root ./my-app --base-url https://yourdomain.com --fix

# 4. Probe live Googlebot, GPTBot, PerplexityBot, and Twitterbot HTML + WAF 403 + Soft 404
python3 vibe-coding-seo-skill/scripts/vibe_seo.py --check-live https://yourdomain.com
```

> On Windows PowerShell/CMD, replace `python3` with `python`.

---

## Install as a Claude Code / Cursor / Gemini Agent Skill

Install directly via Skills CLI:

```bash
npx skills add waterdolphinkiller/vibe-coding-seo-skill
```

Or drop this repository (containing `SKILL.md`, `scripts/`, `references/`, and `assets/`) into your agent's skills directory (**Claude Code**, **Cursor**, **Gemini CLI**, or **Windsurf**). Once installed, ask:

- *"Audit my Lovable SPA and tell me why Google isn't indexing it."*
- *"Fix Bolt.new SEO for `https://myapp.com` and verify live Googlebot & PerplexityBot output."*

## What It Audits (18 Checks)

| Tier | Checks Covered |
| --- | --- |
| **12 BLOCKERS (`FAIL`)** | `EMPTY_SPA_SHELL`, `DEFAULT_BOILERPLATE_META`, `HASH_ROUTER_TRAP`, `NON_CRAWLABLE_NAV`, `PLATFORM_SUBDOMAIN_LOCK`, `NOINDEX_TRAP`, `ROBOTS_TXT`, `SITEMAP_XML`, `SPA_FALLBACK_CONFIG`, `SOFT_404_TRAP`, `PER_ROUTE_METADATA`, `CANONICAL_TAG` |
| **6 POLISH (`WARN`)** | `SOCIAL_OG_META`, `STRUCTURED_DATA`, `LLMS_TXT_AI_READINESS`, `ASYNC_USEEFFECT_CONTENT`, `IMAGE_ALT_TAGS`, `H1_HIERARCHY` |
| **Live Bot Probe** | Compares raw HTTP responses, visible word count, and WAF 403 headers across `Browser`, `Googlebot`, `GPTBot`, `PerplexityBot`, and `Twitterbot`, plus `/robots.txt`, `/sitemap.xml`, `/llms.txt`, and Soft 404 verification. |

## Run Stress Tests

```bash
python3 tests/test_vibe_seo.py
```

## Static-Site & Vibe-Coding SEO/GEO Suite (5-Step Lifecycle)

These five local-first tools cover the complete lifecycle from source code to Google & AI search indexing:

| Step | Lifecycle Layer | Skill Repository | Live Browser Workbench | Install Single Skill |
| :--- | :--- | :--- | :--- | :--- |
| **01** | **Code & SPA Layer** (Lovable / Bolt / v0 / Vite) | **[vibe-coding-seo-skill](https://github.com/waterdolphinkiller/vibe-coding-seo-skill) (You are here)** | [Open X-Ray Tool](https://waterdolphinkiller.github.io/vibe-coding-seo-skill/) | `npx skills add waterdolphinkiller/vibe-coding-seo-skill` |
| **02** | **Hosting Layer** (GitHub Pages / `.nojekyll` / `/repo/`) | [github-pages-seo-skill](https://github.com/waterdolphinkiller/github-pages-seo-skill) | [Open CLI Builder](https://waterdolphinkiller.github.io/github-pages-seo-skill/) | `npx skills add waterdolphinkiller/github-pages-seo-skill` |
| **03** | **Schema & Canonical Layer** (JSON-LD `@graph` / `robots.txt`) | [json-ld-schema-skill](https://github.com/waterdolphinkiller/json-ld-schema-skill) | [Open CanonLD Studio](https://waterdolphinkiller.github.io/json-ld-schema-skill/) | `npx skills add waterdolphinkiller/json-ld-schema-skill` |
| **04** | **AI Discovery Layer** (`llms.txt` v2.1 / GEO / WAF) | [llms-txt-geo-skill](https://github.com/waterdolphinkiller/llms-txt-geo-skill) | [Open GEO Workbench](https://waterdolphinkiller.github.io/llms-txt-geo-skill/) | `npx skills add waterdolphinkiller/llms-txt-geo-skill` |
| **05** | **Search Console & CI Gate** (GSC `Table.csv` / BOM / `action.yml`) | [gsc-indexing-fix-skill](https://github.com/waterdolphinkiller/gsc-indexing-fix-skill) | [Open GSC Doctor](https://waterdolphinkiller.github.io/gsc-indexing-fix-skill/) | `npx skills add waterdolphinkiller/gsc-indexing-fix-skill` |

**Install All 5 Skills at Once (Hub & Claude Code Marketplace):**

```bash
npx skills add waterdolphinkiller/seo-geo-skills --all -g
```

Explore more local-first open-source developer tools by **[waterdolphinkiller](https://github.com/waterdolphinkiller)** at **[waterdolphinkiller.github.io](https://waterdolphinkiller.github.io/)**.

## License

MIT — see [LICENSE](LICENSE).
