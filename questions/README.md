# Question catalogue

Every methodology must answer each question below, or mark it `unresolved`. The identifiers map directly to fields in the engine's `MethodologyConfig`.

This catalogue lists **questions only**. It deliberately takes no position on any of them.

## General

| ID | Question | Config field |
| --- | --- | --- |
| Q-G-01 | What rate of Zakat applies to zakatable wealth? | `rate` |
| Q-G-02 | How should final amounts be rounded, and to what precision? | calculation `rounding` option |

## Nisab

| ID | Question | Config field |
| --- | --- | --- |
| Q-N-01 | Is nisab measured against gold, silver, or the lower of the two? | `nisab.basis` |
| Q-N-02 | What weight of gold, in grams, constitutes nisab, and at what purity? | `nisab.goldGrams` |
| Q-N-03 | What weight of silver, in grams, constitutes nisab, and at what purity? | `nisab.silverGrams` |
| Q-N-04 | Is Zakat due when wealth equals nisab exactly, or only when it exceeds it? | `nisab.comparison` |

## Hawl

| ID | Question | Config field |
| --- | --- | --- |
| Q-H-01 | How is completion of the hawl (one lunar year) determined? | `hawl` |
| Q-H-02 | What happens if wealth falls below nisab during the year? | `hawl` (future) |

## Assets

| ID | Category | Question | Config field |
| --- | --- | --- | --- |
| Q-A-01 | Cash and savings | Is it zakatable, and in what proportion? | `assetTreatment.cash_and_savings` |
| Q-A-02 | Gold | Is it zakatable, including jewellery for personal use? | `assetTreatment.gold` |
| Q-A-03 | Silver | Is it zakatable, including items for personal use? | `assetTreatment.silver` |
| Q-A-04 | Shares and investments | Is the full market value zakatable, or only the underlying zakatable assets? | `assetTreatment.shares_and_investments` |
| Q-A-05 | Cryptocurrency | Is it zakatable, and how is it valued? | `assetTreatment.cryptocurrency` |
| Q-A-06 | Business assets | Which business assets are zakatable, and how are they valued? | `assetTreatment.business_assets` |
| Q-A-07 | Receivables | Are money owed to you and loans you made zakatable, and does collectability matter? | `assetTreatment.receivables` |

## Liabilities

| ID | Category | Question | Config field |
| --- | --- | --- | --- |
| Q-L-01 | Debts due now | Are they deductible, and in what proportion? | `liabilityTreatment.debt_due_now` |
| Q-L-02 | Upcoming instalments | Are long-term debt instalments deductible, and how much of them? | `liabilityTreatment.debt_instalment_upcoming` |
| Q-L-03 | Business payables | Are they deductible? | `liabilityTreatment.business_payables` |
| Q-L-04 | Unpaid bills | Are they deductible? | `liabilityTreatment.unpaid_bills` |
| Q-L-05 | Other liabilities | How should other liabilities be treated? | `liabilityTreatment.other` |

## Valuation is not treatment

Zakath-Engine can value some entries mechanically before any methodology applies: a weight of gold or silver at a supplied price per gram, and a quantity of a security at a supplied unit price. These are arithmetic on the user's inputs and timestamped prices.

They do not answer any question above. For example, valuing ten fund units at their market price does not decide Q-A-04, which asks whether that market value, or only the underlying zakatable assets, is zakatable. Until a methodology resolves a category, the engine blocks any calculation that includes it.

## Proposing a new question

Open an issue with the methodology proposal form and choose **Other**. New questions may require new engine fields. These are added to Zakath-Engine only after the question is accepted here.
