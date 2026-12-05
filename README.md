# Sports Arbitrage System

**I originally designed and developed the entire system from scratch, by hand and without AI-assisted coding tools.** I built the multi-process architecture, the football market parsers, the team-matching logic and the cross-market calculations.

In 2026, I used AI assistance to restore the project for my portfolio, update the documentation, remove private data, create synthetic fixtures and prepare this release.

This Python portfolio archive brings together a calculator and four historical football odds collectors. The calculator runs offline on fictional data. The collector source illustrates how the system collected and normalized data from OPAP and Pinnacle.

## Run the offline demo

From the repository root, use Python 3.12. The demo and tests use the Python standard library.

**Windows**

```powershell
py -3.12 "Main Calculator/bet_spider/runner.py"
py -3.12 -m unittest discover -s tests -v
```

**macOS or Linux**

```bash
python3 "Main Calculator/bet_spider/runner.py"
python3 -m unittest discover -s tests -v
```

The demo loads two fictional records for Example North vs. Example South, matches them across the two sources and reports the result of comparing their opposing totals. The [synthetic fixtures](examples/synthetic/) use reserved `example.invalid` URLs. The tests cover the demo, team-name normalization and preservation of JSON input files.

## The five applications

| Application | Historical role |
| --- | --- |
| [Main Calculator](Main%20Calculator/bet_spider/) | Loaded and cleaned JSON dictionaries, matched team records, compared markets and reported results in the console. |
| [opap_199](opap_199/bet_spider/) | Collected OPAP match totals, team totals and three-way handicaps. |
| [opap_299](opap_299/bet_spider/) | Collected OPAP moneyline, double chance, two-way handicap, both teams to score and rest-of-match markets. |
| [pinnacle_01](pinnacle_01/bet_spider/) | Collected Pinnacle match totals, team totals and three-way handicaps. |
| [pinnacle_99](pinnacle_99/bet_spider/) | Collected Pinnacle moneyline, double chance, two-way handicap and both-teams-to-score markets. |

```mermaid
flowchart LR
    Collectors["Four historical collectors"] --> JSON["Shared JSON dictionaries"]
    JSON --> Calculator["Main Calculator"]
    Fixtures["Included offline fixtures"] --> Calculator
    Calculator --> Clean["Clean and match records"]
    Clean --> Compare["Compare markets"]
    Compare --> Report["Console report"]
```

The collectors used Scrapy, Selenium, XPath and Twisted in the original Python 3.8 environment. Their numbered directory names and historical dependency manifests are retained for reference. Each collector’s runnable entry point displays an archive notice.

## Archive scope

Live collection and browser startup are disabled in the archived entry points. The repository excludes account data, saved browser sessions, original scraped data, automatic login and wager-submission routines. The comparison logic is heuristic, and the sample output illustrates the calculation on fictional inputs.

See the [restoration and publication notes](RESTORATION.md) for the cleanup and verification scope.
