# Simulation design

[Initial settings](../config/simulation.json) cover 50,000 registrations across 30 countries, six acquisition channels and 365 days. Target an approximate 70/30 Android/iOS split. Assign a local time zone per player. Store timestamps in UTC.

## Generation order

1. Generate registration times using normalized calendar weights. Weekend weight is 1.15. Campaign weights are 1.20 on March 1–7 and July 1–15, 1.40 on September 1–14, 1.50 on November 28–30 and 1.25 on December 20–31.
2. Assign player attributes and a hidden behavior profile. Keep this profile out of analytical segmentation.
3. Start a first session for 95% of registrants. Of these, 90% start the tutorial and 80% of starters finish it.
4. Draw activity by age and profile. Multiply by 1.10 for tutorial completion or 0.70 otherwise and 1.15 on weekends. Cap at 1.
5. Generate one, two or three sessions per active day with probabilities 58.5%, 38% and 3.5%. Simulate a match in 70% of sessions against a computer opponent.
6. Generate purchases for potential buyers at 16% per session and 24% in December. Store the paid amount separately from catalog price.
7. Derive events from source actions. Retain source IDs for reconciliation. Write in bounded batches.

| Profile | D1 | D2–7 | D8–30 | D31–90 | D91+ | Potential buyer |
|---|---:|---:|---:|---:|---:|---:|
| Casual | 25% | 10% | 2% | 0.3% | 0.05% | 2% |
| Regular | 55% | 35% | 14% | 4% | 0.8% | 8% |
| Hardcore | 80% | 70% | 45% | 25% | 12% | 25% |

## Expected scale

Plan for about 550–650k sessions, 380–460k matches, 13–18k purchases and 3–4 million events. Counts are planning estimates. Validate a small run before scaling. Inject errors only into a separate test copy and preserve a clean baseline.
