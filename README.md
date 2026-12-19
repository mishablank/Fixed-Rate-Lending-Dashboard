# Fixed-Rate Protocols

> **Eleven ways to lock a borrowing rate on-chain – all live, two of them holding three-quarters of the money, and an honest accounting of how little is behind the rest.**

[![Live](https://img.shields.io/badge/live-fixedrateprotocol.com-C44A36.svg)](https://fixedrateprotocol.com/)
[![Pages](https://img.shields.io/badge/brief-15%20pages-1A1816.svg)](https://fixedrateprotocol.com/)
[![Data](https://img.shields.io/badge/data-as%20of%2018%20Dec%202026-7A6E4F.svg)](#data--methodology)
[![Build](https://img.shields.io/badge/build-none%20·%20single%20file-blue.svg)](#how-its-built)

Almost every corner of DeFi lets the borrowing rate float. **Fixed-Rate Protocols** – published at [fixedrateprotocol.com](https://fixedrateprotocol.com/) under the *Rate.Lock* motif – is a landscape brief on the small set of teams trying to nail the rate down for a fixed term: the niche living beneath variable-rate giants like Aave and Morpho Blue. It walks eleven core protocols page by page, routes one worked example (borrow 10 ETH for three months) through ten different rate-discovery mechanisms, and then does the thing most landscape decks skip – nets the TVL out and admits how small the live field really is.

The conclusion is still unflattering to its own subject, but it is not the conclusion the August 2026 edition reached. Then, the field was Wildcat and Liquity V2 and the best-funded attempt had launched into silence. By 18 December 2026 Morpho Midnight (~$202M) is the largest book here and Wildcat (~$129M outstanding) is second; together they are 76% of a ~$437M field. Strip Midnight out and the other ten, taken together, shrank by a third during 2026, even though Wildcat, Fira and Exactly each grew. The institutional RWA tier next door – ~$14.5B of tokenized Treasuries – is still roughly 33× bigger.

Written as an R3 landscape brief; published in case it saves anyone else the fortnight of protocol-doc archaeology.

---

## What's in it

A single scrolling deck of 15 numbered pages plus a closing panel, with a sticky section nav:

- **Cover** – the field at a glance: a ranked bar chart of all eleven protocols by net TVL, ~$437M in total, and the caveat that the RWA tier next door dwarfs it.
- **02 · Why the niche exists** – what fixed-rate and fixed-term actually mean, why borrowers want them (cash-flow planning, institutional mandates, hedging, structured products), and the three structural reasons the slice stays small: liquidity fragmentation across maturities, rollover risk, and capital-efficiency drag.
- **03 · Worked example** – *borrow 10 ETH for three months*, routed through ten native mechanisms side by side. The clearest single page for seeing how differently each protocol discovers a rate.
- **04 · Cross-cutting** – the field sliced six ways: rate discovery, collateral model, capital efficiency and leverage, flexibility vs. predictability, maturity/scale, and the institutional/RWA lens.
- **05 · What moved in 2026** – nine small-multiple charts, one per protocol, from DefiLlama's daily series. One protocol added ~$200M; the rest, together, lost a third.
- **06 · The comparison matrix** – all eleven protocols against mechanism, fixed term, rate-setter, collateral/risk, status and size, and chains, ranked by net TVL. On tablets and phones each row becomes a card.
- **07 · Morpho Midnight** – the offer-book bet, its growth since launch, and what early exits cost (an analysis supplied by IRIS, attributed as such).
- **08 · IRIS** – the solver bet: a four-step account of how a fixed quote is laid over a variable-rate loan, a schematic of who pays when, and what is still unproven.
- **09–12 · The other deep-dives** – Term Finance and its August 2026 exploit; the tokenized-bond family (TermMax, Fira, Secured Finance); rate-as-a-token and per-maturity pools (Inverse FiRM, Exactly); and the overlay and borrower-led group (IPOR, Wildcat, Liquity V2).
- **13–14 · The institutional / RWA frontier** – the ~$14.5B tokenized-Treasury market that functions as the on-chain risk-free benchmark, then the credit tier where real balance sheets sit (Maple, Centrifuge, Clearpool).
- **15 · Adjacent and wound down** – a timeline of the casualties, the neighbours, and the graveyard: Notional, Yield Protocol, Element/DELV, Goldfinch, TrueFi, plus an explicit note on what was cut from the list and why.
- **Closing** – the honest take, revised, and the open question: is the demand broad or just one well-distributed order book, what does it cost to leave a fixed term early, and can solver-based origination add volume that isolated fixed-term markets could not?

## The eleven protocols

Ranked by net TVL, DefiLlama, 18 December 2026.

| Protocol | Rate discovered by | Status · size |
|---|---|---|
| [Morpho Midnight](https://morpho.org/) | Two-sided offers, no interest-rate model | Live 21 Jul 2026 · **~$202M** TVL, ~$112M active loans |
| [Wildcat](https://wildcat.finance/) | Borrower decree, permissioned lenders | Live · **~$129M outstanding** |
| [Liquity V2](https://www.liquity.org/) | The borrower (rate sets redemption order) | Live · ~$42M |
| [Fira](https://www.fira.money/) | Supply/demand on fixed-maturity bonds | Live · ~$37M net (gross loan book ~$408M) |
| [Inverse · FiRM](https://www.inverse.finance/firm) | Market price of DBR borrowing rights | Live · ~$14M |
| [Exactly](https://exact.ly/) | Per-maturity pool utilization | Live · ~$9.6M |
| [Term Finance](https://www.term.finance/) | Weekly sealed-bid auction, single clearing price | Live after an $8.5M exploit (Aug 2026) · ~$1.8M |
| [Secured Finance](https://secured.finance/) | On-chain order book + Itayose auction | Live · ~$0.5M |
| [IPOR](https://ipor.io/) | Interest-rate swap AMM (overlay on Aave/Compound) | Legacy · ~$0.4M in swap pools |
| [TermMax](https://ts.finance/) | AMM curve on tokenized bonds (FT/XT/GT) | Live · ~$0.2M tracked (was ~$33M in June; see Known gaps) |
| [IRIS](https://lens.iris.credit/posts/about-iris) | Competitive solver RFQ; a bonded solver carries the rate risk on top of Aave / Morpho | Live on Ethereum 10 Nov 2026 · volume not disclosed |

## The headline findings

- **Still two names – just not the same two.** Morpho Midnight and Wildcat are 76% of the field. Nobody else is above $45M.
- **All of 2026's net growth is one protocol.** The field was ~$352M on 1 January and ~$437M on 18 December. Without Midnight it is ~$235M, down a third: Wildcat, Fira and Exactly added ~$68M between them, while Liquity V2, FiRM, Term and TermMax lost ~$183M.
- **The August verdict on Midnight was wrong, or at least early.** It went from ~$1.9M to ~$202M in five months, most of it in ten days in late October, a month after Coinbase began selling fixed-rate bitcoin-backed loans through it – which reads as a distribution event rather than a market forming slowly. The brief now says so on its cover.
- **Fira's headline is still doing the marketing.** Nearly all of its ~$408M loan book is one market in which the Usual DAO, which owns Fira, is the only lender, at 0%. Net TVL is ~$37M – real, growing, and an order of magnitude smaller. Net TVL remains the only honest cross-protocol ruler, so the brief ranks on it throughout.
- **Scale was never the survival trait.** Notional peaked near $976M in 2021 and still wound down after the November 2025 Balancer hack. Goldfinch voted itself into maintenance mode in June 2026. Term Finance lost $8.5M to a malicious governance proposal in August 2026 and sits at a fraction of its former liquidity.
- **The money already moved next door.** ~$14.5B of tokenized Treasuries at about 3.7%, with the top spot changing hands several times in 2026, plus Maple (~$1.6B) in institutional credit. Centrifuge went the other way when its two anchor allocators redeemed.
- **Rate discovery is the real taxonomy.** An offer, a solver RFQ, an auction, a bond price, an order book, a token you hold, pool utilization, a swap overlay, or simple borrower decree – mechanism choice is what actually separates these protocols, not branding.
- **IRIS rejects the fixed-pool premise.** A borrower asks for an exact number of days, registered solvers compete on a fixed quote, the loan opens on Aave or Morpho, and the winning solver's bond pays the difference whenever the variable rate runs above the quote. The minimum bond is thin – about 0.25% of principal on a 30-day USDC loan, enough for a variable rate averaging just under three points above the quote – and once it is used up the rate floats. It is live on Ethereum; it has published no volume, so it is a design and not yet a market.
- **Leaving early is the hidden cost of a fixed term.** IRIS's own analysis of 228 early exits on Midnight (Base) found 93% paid more than their contract rate – a median 4.87% contracted against 14.34% annualized over the days actually used. That is a competitor's dataset, not independently reproduced, and the page labels it that way.

## How it's built

One file. `index.html`, 16 `<section>` blocks. No build step, no bundler, no dependencies to install, no JavaScript.

- **Type** – [Fraunces](https://fonts.google.com/specimen/Fraunces) for display and [Inter](https://fonts.google.com/specimen/Inter) for body, loaded from Google Fonts. These are the only external network requests the page makes.
- **Palette** – defined as CSS custom properties in `:root`: paper `#F2EBDD`, ink `#1A1816`, accent `#C44A36`, plus muted/rule/highlight supporting tones. Two were added for legibility: `--accent-ink` (`#A93B29`) for small accent-coloured text, because the accent itself is only 4.0:1 on paper, and `--context` (`#8C8273`) for de-emphasized chart marks.
- **Charts** – all CSS and inline SVG, no library:
  - *Ranked bars* (cover, Treasuries) are plain list items; each bar's length comes from a `--v` custom property against the list's `--max`.
  - *Line charts* (page 05, Midnight, Term) are inline SVG paths stretched to their box with non-scaling strokes. Every label is HTML positioned over the plot, so text stays legible on a phone instead of shrinking with the SVG.
  - *Meters, paired bars and the term strip* on the Midnight page are divs driven by `--pct` and `--v`.
  - *The IRIS schematic* is a drawing, not data, and says so in its title.
  - Colour is used for emphasis only: the accent marks the thing the text is about, everything else is neutral. The brand accent and olive are too close to tell apart for colour-blind readers, so they are never used as a two-series pair.
- **Responsive** – fluid type via `clamp()`, and main breakpoints at 1080, 960, 900, 720 and 400px (a few components have their own). Below 960px the comparison matrix turns each row into a labelled card (the labels come from each cell's `data-label`) rather than scrolling sideways; below 720px the worked example stacks, forced heading line breaks are dropped, bars move under their labels and the four-step flow becomes a vertical rail.
- **Motion** – rows and cards ease in on scroll where the browser supports scroll-driven animations, and not at all under `prefers-reduced-motion`. Only opacity and offset move; a bar's length is data and is never animated.
- **Favicon** – an inline `data:` URI SVG padlock (the Rate.Lock motif), so there is no icon file to keep in sync.
- **Social preview** – `og.png`, 1200×630, referenced by absolute URL alongside `og:url` and a canonical link.

The same design system backs the sister brief at [trancheprotocol.com](https://trancheprotocol.com/).

The regression tests have no dependencies:

```bash
python3 -B -m unittest discover -s .claude/tests -v
```

`test_iris_content.py` pins the content claims; `test_page_structure.py` pins the things that break silently – page numbering, anchors, matrix cell labels, heading line breaks, the absolute social-image URL, and that the cover chart still sums to the headline figure.

## Updating the numbers

The line charts are generated, the prose is not.

```bash
python3 .claude/tools/sparklines.py --as-of 2026-12-18 --write index.html
```

That downloads each protocol's daily series from DefiLlama, redraws every `<svg data-series="…">` in place, and prints a table of first, last and peak values. Use the table to update the figures in the text by hand: the cover bars (`--v` values and labels), the combined total, the captions under each small chart, the matrix, and the closing stats. Then change the as-of date in the cover, the footers, the meta description and this README, regenerate `og.png` if a headline number moved, and run the tests. Add `--cache DIR` to keep the downloaded JSON for a reproducible re-run.

## Run it locally

Nothing to install:

```bash
git clone https://github.com/mishablank/Fixed-Rate-Lending-Dashboard.git
cd Fixed-Rate-Lending-Dashboard
open index.html          # macOS – or just drag the file into any browser
```

If you want it served over HTTP (closer to production):

```bash
python3 -m http.server 8000
# then visit http://localhost:8000
```

## Deploy

The site is hosted on **Cloudflare Workers** with the static-assets integration, wired to this repository. Push to `main` and the live site rebuilds within seconds – there is no manual deploy step and no CI workflow in the repo.

[`wrangler.jsonc`](wrangler.jsonc) is the whole deploy configuration: the Worker's name, a compatibility date, and the repository root as the assets directory. It is the same config `wrangler deploy` used to generate on the fly at build time. Committing it means two things. Branch builds, which run `wrangler versions upload` and do no auto-detection, now succeed and upload a preview version of each pull request instead of failing. And production no longer depends on what the newest `wrangler` decides to detect. The Worker's name must match the one in the Cloudflare dashboard; the custom domain is attached there, not in this file.

[`.assetsignore`](.assetsignore) keeps `.git`, `.gitignore`, `.wrangler`, `.claude`, `wrangler.jsonc`, `README.md` and itself out of the uploaded asset bundle. Anything added to the repo that should not be publicly fetchable needs a line there.

## Editing conventions

- **En dashes, never em dashes.** Use `–` (or `&ndash;`) throughout. Three separate commits in this repo exist purely to undo em-dash regressions, so it is worth getting right the first time.
- **Every number carries an as-of date.** Figures are stamped in the page footer and in the source note under each chart rather than floated as timeless facts.
- **Net, not gross.** When a protocol's headline figure includes money it lends to itself or recycles, the brief quotes the net figure and says so inline. Fira is the worked case.
- **Say who measured it.** A number from a protocol about a competitor is labelled as that, with what is and is not in the sample. The Midnight early-exit figures are the worked case.
- **Illustrative is labelled illustrative.** A schematic that carries no data says so in its title, not in a footnote.
- **Scope discipline is explicit.** Page 15 lists what was deliberately excluded and why – Pendle fixes *yield* rather than borrowing, Contango pivoted to variable-rate looping, Royco's Dawn is tranching. Keep that list current when the scope is challenged.
- **Layout lives in the stylesheet.** Inline `style` attributes carry custom properties only: chart data (`--v`, `--max`, `--pct`, `--x`, `--y`) and per-chart sizing (`--name-w`, `--val-w`, `--cols`). A raw declaration there fights the breakpoints, which is how the cover headline used to render one word per line on a phone.
- **A space before every heading `<br>`.** Forced line breaks in headings are hidden on small screens; without the space the two words join.
- **Matrix cells need a `data-label`.** That attribute is the field name on the card layout.
- **Page numbering** is hardcoded in each section's `data-slide` attribute and in cross-references in the text. Inserting a page means renumbering both; the structure test will tell you if you missed one.

## Data & methodology

- **Sources** – [DefiLlama](https://defillama.com/) for TVL, active loans, chain splits and exploit records; [rwa.xyz](https://app.rwa.xyz/) (as reported in the press) for the tokenized-Treasury tier; and individual protocol documentation for mechanism detail, including [Introducing IRIS](https://lens.iris.credit/posts/about-iris). IRIS's venues, bond sizing, bond liquidation and exit terms were read at [docs.iris.credit](https://docs.iris.credit/) and in the [iris-core](https://github.com/iris-credit/iris-core) contracts on **19 December 2026**.
- **As-of** – protocol figures are a DefiLlama snapshot taken on **18 December 2026**, so that day's values are intraday and will settle a percent or two either way. Tokenized-Treasury figures are dated **10 December 2026**; individual issuer figures carry their own dates on the page.
- **Field size** – the sum of DefiLlama TVL (which excludes borrowed funds) for ten protocols, with Wildcat counted as credit outstanding because its lenders' money is lent out. IRIS is excluded: it originates on other venues and has published no volume.
- **What is not independently verified** – the Midnight early-exit statistics (IRIS's dataset, not public) and IRIS's quote-time claim. IRIS's 1 to 90 day range at launch is consistent across several launch write-ups but is not in its documentation; its contract accepts one day to two years. The vault-adapter date for Midnight and the Centrifuge allocator redemptions rest on press coverage. Each is worded on the page as reported rather than asserted.
- **Announced by the protocols themselves** – Coinbase's fixed-rate loans on Midnight (Morpho's blog; press coverage dates the launch to 22 September 2026) and Aave Labs' purchase of Avon (Aave's blog; press coverage dates it to 6 November 2026).
- **Scope** – fixed-rate, *fixed-term borrowing*. Yield-fixing protocols, tranching chassis, and variable-rate loopers are covered only as adjacent context.

Because the underlying figures move continuously, treat every number here as a dated snapshot rather than a live feed.

## Known gaps

1. **The eleven are all on EVM chains.** Kamino's fixed-rate borrowing and Loopscale, both on Solana, are now large enough to belong in the comparison. They are mentioned on page 12 and should be assessed properly in the next revision.
2. **TermMax's figure is what DefiLlama tracks, not a verified collapse.** Tracked TVL fell from ~$26M to under $1M in five days in late October 2026 with no announcement, exploit report or migration notice found. Until the cause is known the page calls the number "tracked".
3. **IRIS cannot be sized.** No TVL or volume is published and it does not appear on DefiLlama. Its place in the ranking is a placeholder.
4. **Prose numbers are updated by hand.** Only the chart paths are generated; see *Updating the numbers*.

Closed since this README was first written:

- ~~**Social previews are broken.**~~ Fixed Dec 2026. `og.png` is committed and referenced by absolute URL, with `og:url` and a canonical link; the `your-domain.com` placeholder is gone.
- ~~**The page was unreadable on a phone.**~~ Fixed Dec 2026. An inline font size overrode the mobile headline, the matrix showed two and a half of seven columns, and footers collided.
- ~~**Notional's size was misquoted.**~~ Fixed Dec 2026. "~$843M at wind-down" was a misreading of a residual balance of $843; the protocol peaked near $976M in November 2021 and held about $6M when it wound down.
- ~~**Morpho Midnight is no longer pre-mainnet.**~~ Fixed 1 Aug 2026, and superseded in December: the page's "launched into silence" framing was retired once the book passed $200M.
- ~~**A stale cross-reference.**~~ Fixed 1 Aug 2026, and again in December when two pages were added.

## Credits

Written by [Mike Blank](https://www.linkedin.com/in/mishablank/). Companion brief: [trancheprotocol.com](https://trancheprotocol.com/) – yield tranching protocols, eight chassis compared.

## License

No license file is currently present, so default copyright applies and all rights are reserved. If you want this to be reusable – quotable charts, forkable layout – add a `LICENSE` (MIT for the markup, or CC BY 4.0 if the intent is to license the research and prose).
