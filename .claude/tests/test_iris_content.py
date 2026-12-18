import unittest
from pathlib import Path


ROOT = Path(__file__).parents[2]


class IrisContentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_iris_is_consistently_included_in_the_brief(self) -> None:
        self.assertIn("The eleven core protocols", self.html)
        self.assertIn("One borrower, ten routes", self.html)
        self.assertIn("Live on Ethereum · 10 Nov 2026", self.html)
        self.assertIn("Volume not disclosed", self.html)
        self.assertGreaterEqual(self.html.count("IRIS"), 15)

    def test_iris_uses_its_own_name(self) -> None:
        # The protocol styles itself IRIS; "Iris Credit" was this brief's
        # earlier shorthand, taken from the iris.credit domain.
        self.assertNotIn("Iris Credit", self.html)
        self.assertNotIn("Iris Credit", self.readme)

    def test_metadata_describes_the_current_field(self) -> None:
        title = (
            'content="Eleven ways to lock a borrowing rate. '
            'Two hold three-quarters of the money."'
        )
        self.assertEqual(self.html.count(title), 2)  # og:title + twitter:title

    def test_worked_example_and_taxonomy_include_solver_quotes(self) -> None:
        self.assertIn("Sign a <strong>loan intent</strong>", self.html)
        self.assertIn("<strong>Solver RFQ</strong>", self.html)
        self.assertIn("solver bond covers negative carry", self.html)
        self.assertIn("a solver RFQ", self.readme)

    def test_cross_cutting_inventory_matches_six_lenses(self) -> None:
        self.assertIn("sliced <em>six ways</em>", self.html)
        self.assertIn("field sliced six ways", self.readme)
        self.assertEqual(self.html.count('<div class="obs-num">'), 6)

    def test_matrix_and_deep_dive_mark_iris_as_live_but_unsized(self) -> None:
        self.assertIn("Ethereum (on Aave V3, SparkLend, Morpho Blue)", self.html)
        self.assertIn('<span class="num-block">02</span>', self.html)
        self.assertIn("published no TVL or loan volume", self.html)

    def test_iris_mechanism_is_described_in_four_steps(self) -> None:
        for verb in ("Ask", "Quote", "Open", "Guarantee"):
            self.assertIn(f'<div class="f-verb">{verb}</div>', self.html)
        self.assertIn("illustrative schematic, not market data", self.html)

    def test_early_exit_figures_are_attributed_not_asserted(self) -> None:
        for figure in ("228 early exits", "93%", "4.87%", "14.34%", "29%"):
            self.assertIn(figure, self.html)
        self.assertIn("a competitor", self.html)
        self.assertIn("not independently reproduced", self.html)
        self.assertIn("not independently reproduced", self.readme)

    def test_closing_summary_keeps_live_tvl_separate(self) -> None:
        self.assertIn("by net TVL the live DeFi-native field", self.html)
        self.assertIn(
            "11</span></div><p>core protocols · all live, IRIS the newest",
            self.html,
        )

    def test_iris_source_is_linked_from_html_and_readme(self) -> None:
        source = "https://lens.iris.credit/posts/about-iris"
        self.assertGreaterEqual(self.html.count(source), 2)
        self.assertGreaterEqual(
            self.html.count(f'href="{source}" target="_blank" rel="noopener"'),
            2,
        )
        self.assertIn(source, self.readme)

    def test_readme_inventory_matches_the_brief(self) -> None:
        self.assertIn("## The eleven protocols", self.readme)
        self.assertIn("IRIS", self.readme)
        self.assertIn("Live on Ethereum 10 Nov 2026 · volume not disclosed", self.readme)

    def test_editing_conventions_are_preserved(self) -> None:
        self.assertEqual(self.html.count("<section"), 16)
        em_dash = chr(0x2014)
        self.assertNotIn(em_dash, self.html)
        self.assertNotIn(em_dash, self.readme)


if __name__ == "__main__":
    unittest.main()
