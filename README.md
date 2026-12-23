# eKYC Encyclopedia

A plain-language reference for electronic Know Your Customer: identity checks, biometrics, documents, fraud, regulation, engineering and business.

**Read it here:** [https://nivratti.github.io/ekyc-encyclopedia/](https://nivratti.github.io/ekyc-encyclopedia/)

## Sections

| Tab | Folder | Content |
|-----|--------|---------|
| **Basics** | `docs/00-foundations` | What KYC and eKYC are, complete flow, market, glossary |
| **KYC & AML** | `docs/01-identity-verification`, `docs/07-regulations-standards` | Due diligence, screening, laws by region, ISO and NIST |
| **Biometrics** | `docs/02-biometrics-face` | Face match, liveness, deepfakes, error rates |
| **Documents** | `docs/03-document-verification` | Capture, reading, chips, forgery checks |
| **Digital ID** | `docs/04-digital-identity` | Aadhaar, Singpass, EU wallet, verifiable credentials |
| **Onboarding** | `docs/05-onboarding-workflow` | UX, SDK, API, decisions, review |
| **Fraud** | `docs/06-fraud-risk` | Attack types, signals, prevention |
| **Engineering** | `docs/09-infrastructure`, `docs/08-ai-ml-techniques` | Architecture, security, operation, machine learning |
| **Business** | `docs/11-business-strategy`, `docs/10-case-studies` | Market, cost, product, selling, case studies |

## Work on it locally

Use Python 3.12 from the project root. The site is built with [Zensical](https://zensical.org/), which reads `mkdocs.yml`.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
zensical serve
```

Open http://localhost:8000. Before you push, run the same checks as the workflow:

```sh
zensical build --clean --strict
python tools/check_docs.py
```

`tools/check_docs.py` tests every internal link, anchor and image of the built site, and that each page is in the navigation.

## Add or change a page

1. Create the Markdown file in the matching folder, and add it to `nav` in `mkdocs.yml` and to the list in the section's `index.md`.
2. Keep file names. They are the public addresses.
3. Write short sentences in plain English. Start with what the thing is, use one visual where it helps, and end with *Key takeaways* and related pages.
4. Give a source for numbers, laws and dates. Mark invented example values as such.
5. The `description` at the top of a page is the text for search engines. Keep it in line with the first sentence.
6. Write HTML components as in the existing pages. Styles are in `docs/assets/style.css` with the prefix `ek-`.

Charts and illustrations come from a script. Change the numbers there, not in the SVG files:

```sh
python tools/make_figures.py
```

## Publishing

A pull request builds and checks the site. A push to `main` also publishes it. In the repository settings, *Pages → Source* must be set to *GitHub Actions*.

## Note

Educational reference, not legal advice. The main legal dates and figures were last checked in December 2026. Corrections are welcome as an issue or a pull request.
