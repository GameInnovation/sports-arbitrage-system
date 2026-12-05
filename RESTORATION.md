# Restoration and Publication Notes

## Scope

This portfolio snapshot was prepared from the original project archive in December 2026. All five original application directories are represented.

## Excluded from the portfolio snapshot

- Virtual environments, installed packages, IDE metadata and generated package metadata.
- Browser profiles, copied cookies, cached HTTP requests and responses.
- All original JSON datasets, account credential files, logs, databases, compiled Python files and Windows executables.
- Account login and wager-automation modules, login experiments, and the original credential-management calculator runner.
- Packaging scripts, experimental tests and unused local build helpers.

## Source changes

- Removed account-automation branches, leftover commented login experiments and the unused login stub from the Main Calculator. The original active offline comparison functions are retained.
- Replaced the Main Calculator runner with a deterministic synthetic-data demo. Replaced the JSON loader with a non-destructive, portable loader using a configurable data path.
- Removed browser-profile-copy helpers and their call sites.
- Removed private Windows paths and credential-related comments. Remaining legacy paths use neutral placeholders.
- Kept the four historical collector runners as `.py.txt` references and replaced the runnable entry points with archive notices. Active Scrapy spider classes reject crawler creation, and the archived project settings disable Selenium middleware, HTTP(S) downloads and Scrapy cookies.
- Removed import-time user-agent lookup and two Pinnacle browser calls that clicked a session prompt. The remaining account-related selectors only test whether a page element exists.
- Preserved historical dependency manifests for reference.
- Added synthetic JSON fixtures, tests, documentation and repository ignore rules.

## Verification

The offline demo, the three unit tests and the four collector notices were checked using Python 3.12 with network and browser startup blocked. All Python source was parsed with Python 3.8 grammar. The dependency versions and integrations are preserved as historical references.

The sample teams, league, URLs and numerical inputs are fictional. Verification covered local files and offline entry points.

The publication audit used a source allowlist, local pattern scans and inspection of browser actions, account-state selectors, data fixtures and repository metadata. It found no embedded passwords, credentials, saved cookies, personal account information, automatic login or wager submission in the release tree. This release has no license file.
