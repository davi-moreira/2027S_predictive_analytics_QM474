# Competition 1 data dictionary: BoilerHaul truckload costs

Each row is one truckload that BoilerHaul Logistics, a **fictional** freight broker, quoted and moved in 2025 or 2026.
The data are **synthetic**, written for this course. Everything except `load_cost` is known when BoilerHaul quotes.

| Column | Type | Meaning |
|---|---|---|
| `id` | integer | Row label. Shuffled, so it carries no information; use it only to label predictions |
| `booking_date` | date (text) | Day the customer booked the load, `YYYY-MM-DD` |
| `pickup_date` | date (text) | Day the truck picks the load up, `YYYY-MM-DD` |
| `origin_region` | category, 8 | Region of the pickup: Midwest, Northeast, Southeast, Florida, Texas, Mountain, California, Northwest |
| `dest_region` | category, 8 | Region of the delivery (same list) |
| `shipper_id` | category, 80 | The customer that ships the goods, `S101` to `S180` |
| `equipment` | category, 3 | Trailer type: `dry_van`, `reefer` (refrigerated), `flatbed` |
| `commodity` | category, 11 | What is shipped, for example `fresh_produce`, `steel`, `electronics` |
| `distance_miles` | number | Planned driving distance |
| `billing_miles` | number | Distance on the customer's rate sheet, rounded to 25 miles |
| `transit_hours` | number | Hours the customer allows from pickup to final delivery |
| `extra_stops` | number | Stops between the pickup and the final delivery (0 to 4) |
| `weight_lbs` | number | Weight of the load in pounds; sometimes missing |
| `pallets` | number | Number of pallets; sometimes missing |
| `temp_setpoint_f` | number | Thermostat setting in °F; empty when the trailer is not refrigerated |
| `avg_dwell_hours` | number | Average hours drivers have waited at this load's docks in the past; sometimes missing |
| `cargo_value` | number | Declared value of the goods, in dollars |
| `diesel_price` | number | Diesel price used in the quote for the pickup week, dollars per gallon |
| `quote_channel` | category, 3 | How the request arrived: `portal`, `email`, `phone` |
| **`load_cost`** | number | **Target, only in `train.csv`:** what it cost to move the load, in dollars |

| File | Rows | What it is |
|---|---:|---|
| `train.csv` | 12,000 | Loads with their `load_cost` |
| `test.csv` | 18,000 | Loads to predict; no `load_cost` |
| `sample_submission.csv` | 18,000 | The submission format, `id,load_cost`, filled with the benchmark's predictions |
