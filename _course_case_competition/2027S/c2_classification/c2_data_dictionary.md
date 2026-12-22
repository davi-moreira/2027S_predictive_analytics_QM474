# Competition 2 data dictionary: Thistlebrook large claims

Each row is one policy of Thistlebrook Pet Insurance, a **fictional** insurer, that was in force on January 1, 2026.
One policy covers one pet. The data are **synthetic**, written for this course. Everything except `large_claim` was
known on January 1, 2026.

| Column | Type | Meaning |
|---|---|---|
| `id` | integer | Row label. Shuffled, so it carries no information; use it only to label predictions |
| `species` | category, 2 | `Dog` or `Cat` |
| `breed` | category, 41 | Breed, or a mixed-breed size group |
| `sex` | category, 2 | `Female` or `Male` |
| `neutered` | category, 2 | `Yes` or `No`; sometimes missing |
| `age_years` | number | Age of the pet in years; sometimes missing |
| `weight` | number | Last recorded weight, in the unit given by `weight_unit`; sometimes missing |
| `weight_unit` | category, 2 | `lb` (pounds) or `kg` (kilograms); 1 kg = 2.20462 lb |
| `outdoor_access` | category, 4 | `Indoor only`, `Fenced yard`, `Walks only`, `Free roaming`; sometimes missing |
| `known_condition` | category, 6 | Main health condition on file, or `None reported` |
| `policy_start_date` | date (text) | Day the policy started, `YYYY-MM-DD` |
| `plan` | category, 3 | `Accident Only` (does not cover illness), `Standard`, `Complete` |
| `annual_deductible` | number | Dollars the owner pays before the insurer pays: 100, 250, 500 or 1000 |
| `reimbursement_pct` | number | Share of the bill the insurer pays after the deductible, in percent |
| `monthly_premium` | number | Price of the policy, dollars per month; sometimes missing |
| `enrollment_channel` | category, 4 | How the owner signed up |
| `claims_24m` | number | Claims filed in the last 24 months, or since the policy started if that is less |
| `claims_paid_24m` | number | Total amount of those claims, in dollars |
| `vet_visits_24m` | number | Vet visits on file in the same period |
| `months_since_checkup` | number | Months since the last routine check-up; empty when no check-up is on file |
| `clinic_id` | category, 120 | The veterinary clinic the pet uses |
| `region` | category, 8 | Region of the clinic |
| `pets_in_home` | number | Pets in the household |
| `app_logins_90d` | number | Times the owner opened the Thistlebrook app in the last 90 days |
| **`large_claim`** | 0 or 1 | **Target, only in `train.csv`:** 1 if the policy filed at least one claim above $1,000 during 2026 |

| File | Rows | What it is |
|---|---:|---|
| `train.csv` | 16,000 | Policies with their `large_claim` |
| `test.csv` | 30,000 | Policies to rank; no `large_claim` |
| `sample_submission.csv` | 30,000 | The submission format, `id,large_claim`, filled with the benchmark's probabilities |
