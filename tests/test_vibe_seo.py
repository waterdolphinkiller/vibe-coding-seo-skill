#!/usr/bin/env python3
"""Cross-platform stress test suite for vibe-coding-seo-skill (v2.0 with P0 fixes & WAF/word probe)."""

import json
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CLI = str(REPO_ROOT / "scripts" / "vibe_seo.py")


def run_cli(*args: str):
    r = subprocess.run([sys.executable, CLI, *args], capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def main() -> int:
    failures = []

    def check(name: str, cond: bool, detail: str) -> None:
        print(f"[{'PASS' if cond else 'FAIL'}] {name}: {detail}")
        if not cond:
            failures.append((name, detail))

    tmp_root = Path(tempfile.mkdtemp(prefix="vibe_seo_ci_v2_"))
    try:
        # 1. v0 / Next.js App Router (src/app, no index.html)
        s1 = tmp_root / "s1_v0_next"
        (s1 / "src" / "app" / "pricing").mkdir(parents=True)
        (s1 / "package.json").write_text(json.dumps({"dependencies": {"next": "15.0.0", "react": "19.0.0"}}), encoding="utf-8")
        (s1 / "src" / "app" / "layout.tsx").write_text(
            'export const metadata = {\n'
            '  metadataBase: new URL("https://v0shop.com"),\n'
            '  title: "V0Shop - Fast Storefront",\n'
            '  description: "Buy handcrafted goods online.",\n'
            '  alternates: { canonical: "/" },\n'
            '  openGraph: { title: "V0Shop", description: "Buy handcrafted goods", images: ["/og.png"] },\n'
            '  twitter: { card: "summary_large_image" },\n'
            '};\n',
            encoding="utf-8",
        )
        (s1 / "src" / "app" / "page.tsx").write_text("export default function Home(){ return <h1>V0Shop</h1>; }", encoding="utf-8")
        (s1 / "src" / "app" / "pricing" / "page.tsx").write_text("export default function Pricing(){ return <h1>Pricing</h1>; }", encoding="utf-8")
        (s1 / "src" / "app" / "robots.ts").write_text("export default function robots(){ return {}; }", encoding="utf-8")
        (s1 / "src" / "app" / "sitemap.ts").write_text("export default function sitemap(){ return []; }", encoding="utf-8")
        _, out, _ = run_cli("--root", str(s1), "--json")
        d1 = json.loads(out)
        check("S1_v0_next_routes", "/pricing" in d1["routes"]["public_routes"], str(d1["routes"]["public_routes"]))
        check("S1_v0_next_base_url", d1["base_url"] == "https://v0shop.com", str(d1["base_url"]))
        check("S1_v0_next_zero_blockers", d1["summary"]["blockers"] == 0, str([c["id"] for c in d1["checks"] if c["status"] == "FAIL"]))

        # 2. Todo app + reversed HTML attributes + SVG path noise + private onClick
        s2 = tmp_root / "s2_todo"
        (s2 / "src").mkdir(parents=True)
        (s2 / "package.json").write_text(json.dumps({"devDependencies": {"vite": "5.4.0"}, "dependencies": {"react": "18.3.0"}}), encoding="utf-8")
        (s2 / "index.html").write_text(
            '<!doctype html><html><head>\n'
            '  <title>FocusTodo - Daily Task Manager</title>\n'
            '  <meta content="Manage daily tasks with zero clutter." name="description" />\n'
            '  <link href="https://focustodo.io/" rel="canonical" />\n'
            '</head><body><div id="root"></div></body></html>',
            encoding="utf-8",
        )
        (s2 / "src" / "icons.ts").write_text('export const ICON = { path: "M10 20L30 40", file: { path: "src/assets/logo.svg" } };', encoding="utf-8")
        (s2 / "src" / "App.tsx").write_text('export default function App(){ return <button onClick={() => navigate("/dashboard")}>Sign in</button>; }', encoding="utf-8")
        _, out, _ = run_cli("--root", str(s2), "--json")
        d2 = json.loads(out)
        cmap = {c["id"]: c for c in d2["checks"]}
        check("S2_todo_not_boilerplate", cmap["DEFAULT_BOILERPLATE_META"]["status"] == "PASS", cmap["DEFAULT_BOILERPLATE_META"]["message"])
        check("S2_reversed_canonical", cmap["CANONICAL_TAG"]["status"] == "PASS", cmap["CANONICAL_TAG"]["message"])
        check("S2_no_fake_svg_routes", len(d2["routes"]["public_routes"]) == 1, str(d2["routes"]["public_routes"]))
        check("S2_private_onclick_ok", cmap["NON_CRAWLABLE_NAV"]["status"] == "PASS", cmap["NON_CRAWLABLE_NAV"]["message"])

        # 3. Lovable TanStack Start SSR
        s3 = tmp_root / "s3_tanstack"
        (s3 / "src" / "routes").mkdir(parents=True)
        (s3 / "package.json").write_text(json.dumps({"dependencies": {"@tanstack/react-start": "1.0.0", "lovable-tagger": "1.0.0"}}), encoding="utf-8")
        (s3 / "src" / "routes" / "__root.tsx").write_text('export const Route = createRootRoute({});', encoding="utf-8")
        (s3 / "src" / "routes" / "index.tsx").write_text('export default function Index(){ return <h1>Nova</h1>; }', encoding="utf-8")
        (s3 / "src" / "routes" / "features.tsx").write_text('export default function Features(){ return <h1>Features</h1>; }', encoding="utf-8")
        (s3 / "src" / "routes" / "blog.$slug.tsx").write_text('export default function Post(){ return <h1>Post</h1>; }', encoding="utf-8")
        _, out, _ = run_cli("--root", str(s3), "--json")
        d3 = json.loads(out)
        check("S3_tanstack_platform", d3["platform"] == "lovable-tanstack-ssr", d3["platform"])
        check("S3_tanstack_routes", "/features" in d3["routes"]["public_routes"] and "/blog/$slug" in d3["routes"]["dynamic_routes"], str(d3["routes"]))

        # 4. P0 Fixes: Multi-route un-prerendered SPA must NOT hardcode homepage canonical, MUST emit strict _redirects + 404.html
        s4 = tmp_root / "s4_p0_spa"
        (s4 / "public").mkdir(parents=True)
        (s4 / "src").mkdir(parents=True)
        (s4 / "package.json").write_text(json.dumps({"homepage": "https://safeapp.com", "devDependencies": {"vite": "5.4.0"}, "dependencies": {"react-router-dom": "6.26.0"}}), encoding="utf-8")
        (s4 / "public" / "robots.txt").write_text("User-agent: *\nDisallow: /internal-beta/\n", encoding="utf-8")
        (s4 / "index.html").write_text('<html><head><title>Safe "Quote" App</title><link rel="canonical" href="https://safeapp.com/" /></head><body><div id="root"></div></body></html>', encoding="utf-8")
        (s4 / "src" / "App.tsx").write_text('<Routes><Route path="/" element={<A/>} /><Route path="/pricing" element={<B/>} /><Route path="*" element={<NotFound/>} /></Routes>', encoding="utf-8")
        _, out, _ = run_cli("--root", str(s4), "--fix", "--json")
        d4 = json.loads(out)
        robots_after = (s4 / "public" / "robots.txt").read_text(encoding="utf-8")
        html_after = (s4 / "index.html").read_text(encoding="utf-8")
        redirects_after = (s4 / "public" / "_redirects").read_text(encoding="utf-8")
        static_404 = (s4 / "public" / "404.html").read_text(encoding="utf-8")
        check("S4_preserve_custom_disallow", "Disallow: /internal-beta/" in robots_after and "Sitemap: https://safeapp.com/sitemap.xml" in robots_after, "ok")
        check("S4_html_quote_escaped", 'content="Safe &quot;Quote&quot; App"' in html_after, "escaped ok")
        check("S4_no_shared_canonical_trap", 'rel="canonical"' not in html_after, "shared canonical stripped")
        check("S4_strict_redirects_and_404", "/pricing    /index.html   200" in redirects_after and "/*    /404.html     404" in redirects_after and "noindex" in static_404, "strict 404 ok")

        # 5. Live HTTP probe: detects empty shell, WAF 403 on GPTBot, visible_words & Soft 404
        class MockHandler(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                ua = (self.headers.get("User-Agent") or "").lower()
                if self.path == "/robots.txt":
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(b"User-agent: *\nAllow: /\n")
                elif self.path == "/sitemap.xml":
                    self.send_response(404)
                    self.end_headers()
                elif "gptbot" in ua:
                    self.send_response(403)
                    self.send_header("cf-mitigated", "challenge")
                    self.end_headers()
                    self.wfile.write(b"<html><title>Just a moment...</title><body>Verify you are human</body></html>")
                else:
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html")
                    self.end_headers()
                    self.wfile.write(b'<html><head><title>Vite + React + TS</title></head><body><div id="root"></div></body></html>')

        srv = HTTPServer(("127.0.0.1", 0), MockHandler)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            _, out, _ = run_cli("--root", str(s2), "--check-live", f"http://127.0.0.1:{port}/", "--json")
            d5 = json.loads(out)
            v = d5["live_probe"]["verdict"]
            check(
                "S5_live_waf_and_words",
                v["crawler_gets_rendered_html"] is False
                and v["waf_blocking_ai_bots"] is True
                and v["soft_404_detected"] is True
                and v["googlebot_visible_words"] == 0,
                str(v),
            )
        finally:
            srv.shutdown()

        print(f"\nPassed {15 - len(failures)}/15 tests.")
        return 1 if failures else 0
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
