"""Offline release checks. Run: python3 -m unittest discover -s tests"""
from html.parser import HTMLParser
from pathlib import Path
import unittest
from urllib.parse import urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
HOST = "ossmxun.net"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.canonical = []
        self.robots = set()
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonical.append(a.get("href"))
        if tag == "meta" and a.get("name", "").lower() == "robots":
            self.robots.update(part.strip().lower() for part in a.get("content", "").split(","))


class PublicPages(unittest.TestCase):
    def test_sitemap_is_discoverable_and_lists_indexable_canonical_pages(self):
        self.assertIn("Sitemap: https://ossmxun.net/sitemap.xml", (ROOT / "robots.txt").read_text().splitlines())
        tree = ElementTree.parse(ROOT / "sitemap.xml")
        urls = [x.text for x in tree.findall("{*}url/{*}loc")]
        self.assertIn("https://ossmxun.net/", urls)
        self.assertIn("https://ossmxun.net/contact.html", urls)
        self.assertEqual(len(urls), len(set(urls)))
        for url in urls:
            with self.subTest(url=url):
                parts = urlsplit(url)
                self.assertEqual((parts.scheme, parts.netloc), ("https", HOST))
                path = ROOT / (parts.path.lstrip("/") or "index.html")
                self.assertTrue(path.is_file())
                page = Page(path)
                self.assertEqual(page.canonical, [url])
                self.assertNotIn("noindex", page.robots)

    def test_error_pages_are_not_indexable(self):
        for status in (400, 401, 403, 404, 500, 502):
            with self.subTest(status=status):
                self.assertIn("noindex", Page(ROOT / f"{status}.html").robots)
