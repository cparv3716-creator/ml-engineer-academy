# Dataset provenance

`study_sessions.csv` is an explicitly synthetic, six-row teaching fixture authored for this curriculum. Names are fictional. It is not evidence about learning, student outcomes or model performance. It is provided under CC0-1.0 for unrestricted reuse. Missing numeric fields are empty; a recorded zero is a real value within this fixture. `session_id` is the unique row key. `learner` may repeat; split by learner when evaluating generalization to unseen people. Dates are ISO 8601 calendar dates.

Expected checks: six unique sessions, five observed `minutes` values, four unique learners, two cohorts, five observed scores. Observed minutes sum to 180 and mean to 36. Cohort A has mean minutes 37.5, cohort B 35. Empty values are missing, not zero. No causal claim should be made from these rows.

Project briefs referring to public data do not bundle it. Record original source, license, download date, checksum, schema, usage restrictions and split strategy before use. Do not place private or restricted data here.
