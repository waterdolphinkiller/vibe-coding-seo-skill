import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_vibe_seo import audit_project
from fix_vibe_seo import _build_robots_txt, _build_sitemap_xml, fix_project

BASE = "https://example.org"
SITEMAP = f"Sitemap: {BASE}/sitemap.xml\n"


class OutputIntegrityTests(unittest.TestCase):
    def audit_robots(self, content):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "robots.txt").write_bytes(content.encode("utf-8"))
            checks = audit_project(root, BASE)["checks"]
            return next(c for c in checks if c["id"] == "ROBOTS_TXT")["status"]

    def test_robot_groups_and_xml(self):
        blocked = "User-agent: *\n# all pages\nDisallow: /\n" + SITEMAP
        self.assertEqual(self.audit_robots(blocked), "FAIL")
        crlf = "User-agent: TestBot\r\nUser-Agent: *  # global\r\nDisallow: / # all\r\n"
        self.assertEqual(self.audit_robots(crlf + SITEMAP), "FAIL")
        self.assertEqual(self.audit_robots(blocked + "Allow: /public/\n"), "PASS")
        targeted = "User-agent: BadBot\nDisallow: /\nUser-agent: *\nAllow: /\n"
        self.assertEqual(self.audit_robots(targeted + SITEMAP), "PASS")
        self.assertEqual(self.audit_robots(blocked + targeted.split("User-agent: *")[0]), "FAIL")

    def test_policy_preserved_at_root_and_in_public(self):
        policy = "User-agent: *\nDisallow: /\nUser-agent: BadBot\nDisallow: /private/\n"
        self.assertEqual(_build_robots_txt(BASE, policy), policy)
        for folder in ("", "public"):
            with TemporaryDirectory() as tmp:
                root = Path(tmp)
                path = root / folder / "robots.txt"
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(policy.encode())
                fix_project(root, BASE)
                self.assertEqual(path.read_bytes(), policy.encode())
                self.assertEqual(list(root.rglob("robots.txt")), [path])
                self.assertEqual(self.audit_robots(path.read_text() + SITEMAP), "FAIL")

    def test_independent_sitemaps(self):
        targeted = "User-agent: BadBot\nDisallow: /\nUser-agent: *\nAllow: /\n"
        news = targeted + f"Sitemap: {BASE}/news.xml\n"
        multi = news + SITEMAP
        for existing in (multi, news, news + f"sitemap: {BASE}/sitemap.xml # main\n"):
            result = _build_robots_txt(BASE, existing)
            self.assertIn(news, result)
            self.assertEqual(result.count(f"{BASE}/sitemap.xml"), 1)
            self.assertEqual(_build_robots_txt(BASE, result), result)

    def test_sitemap_xml_round_trip(self):
        routes = ["/food&drink", "/menu?a=1&b=2"]
        xml = ET.fromstring(_build_sitemap_xml(BASE, routes))
        self.assertEqual([el.text for el in xml.findall(".//{*}loc")], [BASE + r for r in routes])
