"""Structural checks that keep the page honest on a phone and in a link preview.

No dependencies: the page is parsed with regular expressions on purpose, so the
test runs anywhere Python does.
"""
import json
import re
import struct
import unittest
from pathlib import Path


ROOT = Path(__file__).parents[2]
PAGES = 15  # numbered pages; the closing panel is unnumbered


class PageStructureTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.body = cls.html.split("</style>", 1)[1]
        cls.css = cls.html.split("<style>", 1)[1].split("</style>", 1)[0]

    def test_page_is_static_and_declares_a_mobile_viewport(self) -> None:
        self.assertIn('name="viewport" content="width=device-width', self.html)
        self.assertNotIn("<script", self.html)

    def test_page_numbers_run_in_order(self) -> None:
        numbered = re.findall(r'data-slide="(\d\d) / (\d\d)"', self.body)
        self.assertEqual(
            numbered,
            [(f"{n:02d}", f"{PAGES:02d}") for n in range(2, PAGES + 1)],
        )

    def test_every_section_has_an_anchor_and_nav_links_resolve(self) -> None:
        sections = re.findall(r"<section[^>]*>", self.body)
        ids = [re.search(r' id="([a-z]+)"', tag) for tag in sections]
        self.assertTrue(all(ids), "every <section> needs an id")
        known = {match.group(1) for match in ids} | {"top"}
        for target in re.findall(r'href="#([a-z]+)"', self.body):
            self.assertIn(target, known)

    def test_inline_styles_only_carry_data(self) -> None:
        # Layout lives in the stylesheet so the breakpoints can override it.
        # The only inline styles allowed are custom properties feeding a chart.
        for style in re.findall(r' style="([^"]*)"', self.body):
            self.assertRegex(style, r"^(\s*--[a-z-]+:\s*[^;]+;?)+$")

    def test_matrix_cells_are_labelled_for_the_card_layout(self) -> None:
        matrix = self.body.split('<table class="matrix">', 1)[1].split("</table>", 1)[0]
        rows = re.findall(r"<tr>(.*?)</tr>", matrix.split("<tbody>", 1)[1], re.S)
        self.assertEqual(len(rows), 11)
        for row in rows:
            cells = re.findall(r"<td([^>]*)>", row)
            self.assertEqual(len(cells), 7)
            self.assertTrue(all("data-label=" in cell for cell in cells[1:]))
        self.assertIn("td[data-label]::before", self.css)

    def test_heading_breaks_can_be_dropped_on_small_screens(self) -> None:
        # Forced line breaks are hidden below the tablet breakpoint, so each one
        # needs a space before it or the two words join.
        for heading in re.findall(r"<h[12][^>]*>(.*?)</h[12]>", self.body, re.S):
            self.assertNotRegex(heading, r"\S<br>")

    def test_external_links_do_not_leak_the_opener(self) -> None:
        self.assertNotRegex(self.body, r'target="_blank"(?! rel="noopener")')

    def test_headline_total_matches_the_cover_chart(self) -> None:
        chart = self.body.split('<ol class="bars"', 1)[1].split("</ol>", 1)[0]
        values = [float(v) for v in re.findall(r'<li[^>]*style="--v: ([\d.]+)"', chart)]
        self.assertEqual(len(values), 11)
        self.assertEqual(values, sorted(values, reverse=True), "bars must stay ranked")
        self.assertAlmostEqual(sum(values), 437, delta=1.5)
        self.assertGreaterEqual(self.body.count("~$437M"), 4)

    def test_social_preview_is_absolute_and_present(self) -> None:
        url = "https://fixedrateprotocol.com/og.png"
        self.assertIn(f'property="og:image" content="{url}"', self.html)
        self.assertIn(f'name="twitter:image" content="{url}"', self.html)
        self.assertIn('rel="canonical" href="https://fixedrateprotocol.com/"', self.html)
        data = (ROOT / "og.png").read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", data[16:24]), (1200, 630))

    def test_deploy_config_serves_the_page_and_nothing_else(self) -> None:
        # Plain JSON on purpose, so this parses without a JSONC reader.
        config = json.loads((ROOT / "wrangler.jsonc").read_text(encoding="utf-8"))
        self.assertEqual(config["name"], "fixedrateprotocol")
        self.assertEqual(config["assets"]["directory"], ".")
        self.assertRegex(config["compatibility_date"], r"^\d{4}-\d{2}-\d{2}$")
        # The assets directory is the repo root, so everything that is not the
        # site has to be listed here or it becomes publicly fetchable.
        ignored = (ROOT / ".assetsignore").read_text(encoding="utf-8").split()
        for path in (".git", ".claude", "wrangler.jsonc", "README.md", ".assetsignore"):
            self.assertIn(path, ignored)
        for served in ("index.html", "og.png"):
            self.assertNotIn(served, ignored)
            self.assertTrue((ROOT / served).is_file())


if __name__ == "__main__":
    unittest.main()
