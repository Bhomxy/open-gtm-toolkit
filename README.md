# Open GTM Engineering Toolkit

A beginner-friendly project for learning how to turn go-to-market strategy into repeatable, measurable workflows. It starts with a transparent company-level lead scoring tool for B2B teams and a practical guide to defining an ideal customer profile (ICP).

## Why this project?

GTM beginners can learn the terminology without understanding how to translate it into data, rules and decisions. This project provides a small reproducible example that runs locally without paid APIs, credentials or external services.

## Browser workspace (v0.2)

Download or clone this repository, then open `web/index.html` in your browser. No server or installation is required. Define an ICP, adjust weights, upload a company CSV, view ranked results and export them. The default fictional demo is loaded automatically. All processing is local to your browser.

Run the browser scoring engine's automated tests with `node web/engine.test.js` (Node.js required). The Python CLI remains supported and uses its original fixed rule set. The browser interface itself still needs manual cross-browser testing.

## Quick start

Requires Python 3.9+; no third-party packages are needed. From the repository root:

```bash
python3 lead_score.py examples/companies.csv examples/scored_companies.csv
python3 -m unittest discover -s tests -v
```

The input contains five fictional companies. The output ranks them by fit and includes explanations for each score. The rules are illustrative, not validated predictors of conversion.

## Repository contents

- `web/` — browser dashboard, configurable scoring engine and automated engine tests.
- `lead_score.py` — CSV scoring and ranking tool.
- `examples/` — fictional input and reproducible output.
- `tests/` — automated tests.
- `docs/lead-scoring.md` — workflow and limitations.
- `templates/icp.md` — worksheet for defining your own ICP.
- `CONTRIBUTING.md` — contribution guidelines.

## Roadmap

- [x] Build and test a local scoring prototype.
- [ ] Validate scoring criteria with an actual business use case.
- [x] Add configurable ICP rules and additional scoring engine tests in the browser workspace.
- [ ] Document a consent-aware CRM or n8n integration.
- [ ] Evaluate AI-assisted company research with citations and human review.

## Responsible use

Use legitimate company-level data and verify buying signals before outreach. Missing data is not proof of poor fit. Do not publish customer lists, credentials, personal information or confidential business data. The tool does not scrape websites or send messages.

## Project status and authorship

Early prototype, developed with AI assistance. The sample data are synthetic; no adoption, customer outcomes or external open-source contributions are claimed. The maintainer should review, test and adapt the code before using it operationally.

## License

MIT. See `LICENSE`.
