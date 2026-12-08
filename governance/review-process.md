# Review process

This document describes how a methodology moves from idea to approved specification. Statuses match the `status` field in the [Zakath-Engine methodology model](https://github.com/Zakath-Online/Zakath-Engine/blob/main/docs/methodology-model.md).

## Statuses

| Status | Meaning | Usable by the engine? |
| --- | --- | --- |
| `proposed` | A draft specification exists | Only with results marked not authoritative |
| `under_review` | One or more reviewers are examining the draft | Only with results marked not authoritative |
| `approved` | The review record confirms approval | Yes, with authoritative results |
| `deprecated` | Superseded or withdrawn | No new calculations |

## Stages

### 1. Proposal

Open an issue with the **methodology proposal** form. State the question, the positions, and verifiable sources for each. Maintainers check that the proposal is complete and follows the [source standards](source-standards.md). They do not judge its religious merit.

### 2. Specification draft

Copy [templates/methodology-specification.md](../templates/methodology-specification.md) into `methodologies/<id>/specification.md` and open a pull request. A maintainer assigns the next identifier (`ZO-M-0001`, `ZO-M-0002`, and so on). The draft must:

- answer every question in the [question catalogue](../questions/README.md), or mark it `unresolved`;
- include worked examples with expected results;
- include a machine-readable config based on [templates/methodology-config.example.json](../templates/methodology-config.example.json) that passes the [config schema](../schema/README.md) check in CI.

The draft's status is `proposed`.

### 3. Scholarly review

One or more reviewers who meet the [reviewer criteria](reviewers.md) examine the draft. Their comments are made on the pull request, in public, unless a reviewer asks to respond privately; in that case a summary is published.

Status becomes `under_review`. Reviewers may request changes, which return the draft to stage 2.

### 4. Approval

Approval requires a completed [review record](../templates/review-record.md) that is:

- signed off by the reviewer(s), with written consent to be named, or recorded anonymously if they prefer;
- linked from the specification;
- merged into `methodologies/<id>/review-record.md`.

Status becomes `approved`, and the version is tagged.

### 5. Encoding

A pull request to [Zakath-Engine](https://github.com/Zakath-Online/Zakath-Engine) registers the config and adds tests that reproduce every worked example in the specification.

## Changes and versions

- A change in any value, including a correction, creates a new **version** and goes through review again.
- Editorial changes (typos, clearer wording, extra references that do not change a position) are patch releases and need maintainer review only.
- Deprecation is recorded with a reason and a pointer to any successor.

## Conflicts of interest

Reviewers declare any relationship that could reasonably be seen as affecting their judgement. Declarations are recorded in the review record.
