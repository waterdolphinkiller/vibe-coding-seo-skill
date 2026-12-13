/**
 * Optional Cloudflare Worker CORS Proxy for Vibe Site X-Ray (https://waterdolphinkiller.github.io/vibe-coding-seo-skill/)
 * Deploy in 30 seconds on Cloudflare Workers free tier (100,000 requests/day) to enable live URL scanning from GitHub Pages.
 */

const AGENTS = {
  googlebot: "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
  gptbot: "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.2; +https://openai.com/gptbot",
  perplexitybot: "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot",
  twitterbot: "Twitterbot/1.0",
};

function extractMeta(html, key) {
  const re = new RegExp(`<meta[^>]+(?:name|property)=["']${key}["'][^>]+content=["']([^"']*)["']`, "i");
  const reRev = new RegExp(`<meta[^>]+content=["']([^"']*)["'][^>]+(?:name|property)=["']${key}["']`, "i");
  return (html.match(re)?.[1] || html.match(reRev)?.[1] || "").trim();
}

function visibleWordCount(html) {
  const stripped = html
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/\s+/g, " ")
    .trim();
  return stripped ? stripped.split(/\s+/).length : 0;
}

async function probe(url, ua) {
  const res = await fetch(url, { headers: { "User-Agent": ua, Accept: "text/html" }, redirect: "follow" });
  const body = await res.text();
  const title = (body.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1] || "").replace(/\s+/g, " ").trim();
  const emptyRoot = /<div\s+id=["'](?:root|app)["'][^>]*>\s*<\/div>/i.test(body);
  const wafBlocked = res.status === 403 || res.headers.has("cf-mitigated") || /verify you are human|just a moment\.\.\./i.test(body);
  return {
    status: res.status,
    bytes: body.length,
    emptyRoot,
    wafBlocked,
    words: visibleWordCount(body),
    title,
    description: extractMeta(body, "description"),
    ogTitle: extractMeta(body, "og:title"),
    ogDescription: extractMeta(body, "og:description"),
    ogImage: extractMeta(body, "og:image"),
    hasH1: /<h1\b/i.test(body),
  };
}

export default {
  async fetch(request) {
    const corsHeaders = {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "GET, OPTIONS",
      "Content-Type": "application/json",
    };
    if (request.method === "OPTIONS") return new Response(null, { headers: corsHeaders });

    const target = new URL(request.url).searchParams.get("url");
    if (!target || !/^https?:\/\//i.test(target)) {
      return new Response(JSON.stringify({ error: "Provide ?url=https://example.com" }), { status: 400, headers: corsHeaders });
    }

    try {
      const origin = new URL(target).origin;
      const [googlebot, gptbot, perplexitybot, twitterbot, robotsRes, sitemapRes, notFoundStatus] = await Promise.all([
        probe(target, AGENTS.googlebot),
        probe(target, AGENTS.gptbot),
        probe(target, AGENTS.perplexitybot),
        probe(target, AGENTS.twitterbot),
        fetch(`${origin}/robots.txt`).then((r) => r.status).catch(() => 0),
        fetch(`${origin}/sitemap.xml`).then((r) => r.status).catch(() => 0),
        fetch(`${origin}/__vibe_seo_404_check__`, { headers: { "User-Agent": AGENTS.googlebot } }).then((r) => r.status).catch(() => 404),
      ]);
      return new Response(
        JSON.stringify({
          url: target,
          googlebot,
          gptbot,
          perplexitybot,
          twitterbot,
          soft404: notFoundStatus === 200,
          robotsOk: robotsRes === 200,
          sitemapOk: sitemapRes === 200,
        }),
        { headers: corsHeaders }
      );
    } catch (err) {
      return new Response(JSON.stringify({ error: String(err) }), { status: 500, headers: corsHeaders });
    }
  },
};
