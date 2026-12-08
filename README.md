<div align="center">

<a href="https://methodology.zakath.online"><img src=".github/assets/banner.png" alt="Zakath-Methodologies: scholarship, documented" width="100%"></a>

<h1>Zakath-Methodologies</h1>

<p><strong>Documented, versioned and reviewable Zakat methodologies: the single source of every ruling Zakath Online software applies.</strong></p>

<p>
  <a href="https://github.com/Zakath-Online/Zakath-Methodologies/actions/workflows/docs.yml"><img src="https://github.com/Zakath-Online/Zakath-Methodologies/actions/workflows/docs.yml/badge.svg" alt="Docs checks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-CC%20BY%204.0-0f5132" alt="Licence: CC BY 4.0"></a>
  <img src="https://img.shields.io/badge/approved%20methodologies-0-c9a227" alt="Approved methodologies: 0">
  <img src="https://img.shields.io/badge/status-drafting-c9a227" alt="Status: drafting">
</p>

<p>
  <a href="https://methodology.zakath.online"><strong>methodology.zakath.online</strong></a> ·
  <a href="governance/review-process.md">Review process</a> ·
  <a href="governance/principles.md">Principles</a> ·
  <a href="governance/source-standards.md">Source standards</a> ·
  <a href="questions/README.md">Open questions</a> ·
  <a href="governance/reviewer-faq.md">Reviewer FAQ</a>
</p>

</div>

---

> [!IMPORTANT]
> **No methodology has been approved.** This repository currently holds the *process* for documenting and reviewing methodologies, not rulings. Nothing here is a fatwa. Zakath Online does not claim the endorsement of any scholar or institution.

## Why this repository exists

Zakat calculators often hide the scholarly choices they make: which assets count, which debts are deductible, which nisab applies, how hawl is tracked. Zakath Online separates those choices from the code:

- **Zakath-Methodologies** documents each choice, with sources, in a versioned specification that qualified reviewers examine in the open.
- **[Zakath-Engine](https://github.com/Zakath-Online/Zakath-Engine)** applies only what a specification says. Anything unresolved blocks the calculation rather than guessing.

Users can always see which methodology produced their result, its version and its review status.

## How a methodology becomes usable

```mermaid
flowchart LR
  A[Proposal<br/>issue form] --> B[Specification draft<br/>templates/]
  B --> C[Scholarly review<br/>review record]
  C -->|changes requested| B
  C -->|approved| D[Published<br/>methodologies/]
  D --> E[Encoded in Zakath-Engine<br/>with worked-example tests]
```

Read the full [review process](governance/review-process.md).

## Repository structure

| Path | Contents |
| --- | --- |
| [governance/](governance/) | Principles, review process, reviewer criteria and source standards |
| [templates/](templates/) | Specification, review record and machine-readable config templates |
| [schema/](schema/) | JSON Schema for methodology configs, checked in CI |
| [methodologies/](methodologies/) | Published methodologies and their review records (none yet) |
| [questions/](questions/) | The catalogue of questions every methodology must answer |

## Contributing

- **Scholars and students of knowledge:** review drafts, or propose a methodology using the methodology proposal issue form.
- **Everyone:** improve clarity, check citations and translations, and flag inaccuracies.

Every source must be real and precisely referenced, and no endorsement may be implied. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [source standards](governance/source-standards.md).

## The Zakath Online ecosystem

| Repository | Role |
| --- | --- |
| [Zakath-Engine](https://github.com/Zakath-Online/Zakath-Engine) | Applies approved methodologies deterministically |
| **Zakath-Methodologies** | This repository |
| [Zakath-Web](https://github.com/Zakath-Online/Zakath-Web) | Website and calculator at [zakath.online](https://zakath.online) |
| [Zakath-Integrations](https://github.com/Zakath-Online/Zakath-Integrations) | Price and exchange-rate data |
| [Zakath-Docs](https://github.com/Zakath-Online/Zakath-Docs) | Contributor handbook at [docs.zakath.online](https://docs.zakath.online) |

## Licence

Original content is licensed under [CC BY 4.0](LICENSE). Quoted Qur'anic text, hadith, translations and other third-party material keep their own terms and are excluded from this licence.

<div align="center"><sub>Built in the open by Zakath Online contributors.</sub></div>
