# POC Learning Lab — Month 2 (POCs 07–12)

A learning lab from **GAI Observe LLC**: the second month of proof-of-concept
builds for multi-agent systems that perceive the world and coordinate in
conversation. Month 1 (POCs 01–06) is at
[`GAI-Engineering/poc-learning-lab`](https://github.com/GAI-Engineering/poc-learning-lab)
(released 2026-10-30).

Each POC follows the Month 1 pattern: a runnable reference build with its
recorded runs, documented as a study notebook with its sources, data and
charts. Every POC here is **INTERIM**: a scripted demonstration on synthetic
data, labelled ILLUSTRATIVE, until it passes independent evaluation.

**Disclosure:** the notebooks, posts and study text in this lab were produced
with AI assistance, working from the recorded run evidence in each folder;
every figure is checked against that evidence before release.

## The notebooks

| # | Notebook | The idea to steal | Status |
|---|----------|-------------------|--------|
| 07 | Seeing in Layers | Perception Is an Appeals Court | INTERIM — built 2026-10-27; evaluation pending |
| 08 | Termination Is a Contract | Every Conversation Is a Loan | INTERIM — built 2026-10-27; evaluation pending |
| 09 | Four Ways Conversations Break | Success Theatre | INTERIM — built 2026-10-27; evaluation pending |
| 10 | What Seeing Agents Get Wrong | Confidence Is a Claim, Not a Feeling | INTERIM — built 2026-11-01; evaluation pending |
| 11 | Production Rules for Talking Systems | Production Is Promise-Keeping | INTERIM — built 2026-11-01; evaluation pending |
| 12 | Sector Build: Healthcare, End to End | The Human Is Not the Fallback | INTERIM — built 2026-11-01; evaluation pending |

## How to use this lab

- Each folder under `notebooks/` is self-contained: a README summary, the
  runnable build (`poc/`), its recorded runs (`runs/`), perturbation tests
  (`tests/`), the source pack, the data and the charts.
- Run a POC from the repository root, for example
  `python notebooks/07-seeing-in-layers/poc/layers.py`, and compare what it
  prints with `runs/run-01.txt`. Run its checks with
  `python notebooks/07-seeing-in-layers/tests/test_perturbation.py`.
- Each POC's mode and dates are in [`ROADMAP.md`](ROADMAP.md); the
  execution flows are in
  [`diagrams/TECHNICAL-FLOWS.md`](diagrams/TECHNICAL-FLOWS.md).
- Open a notebook in Colab with the badge in its README, or run it locally
  after `pip install -r requirements.txt`.
- Data and charts are labelled **MEASURED** (from runs executed and recorded)
  or **ILLUSTRATIVE** (worked examples that teach the pattern). They are
  never blended. All data is synthetic.
- Corrections are welcome: open an Issue on this repo. Evidence wins
  arguments here.

## License

Code: MIT. Written and visual content: CC BY 4.0. See `LICENSE` and
`LICENSE-CONTENT.md`.
