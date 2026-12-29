# Metric definitions

Use UTC calendar days unless explicitly reporting local behavior. The exclusive cutoff is 2026-01-01 00:00 UTC. Count unique player IDs. Use a full date spine, include zero-activity dates and return NULL for an undefined ratio.

## Acquisition and engagement

- New players count registrations in the period. Channel share divides channel registrations by all registrations. Monthly growth divides change by the previous month's total.
- Tutorial completion divides distinct completers by signups. For Q17, require completion on the UTC signup day.
- DAU counts players starting at least one session. WAU and MAU count distinct players over the last 7 or 30 days including today. Flag incomplete windows. Stickiness is DAU / MAU.
- Average session duration uses completed sessions. Sessions per active user and playtime per active user divide session count and total duration by distinct active players, respectively.

## Retention and churn

Exact-day Dn is the share of eligible signups with a session start on signup date + n. Include never-active signups. For each horizon exclude signups whose observation date falls beyond the last complete day. A December 28 signup can contribute to D1 but cannot yet contribute to D7.

At day end, days since the last session start determine status. Active means 0–6, inactive 7–29 and churned 30 or more. Keep never-active accounts separate. Monthly churn counts distinct players active at the previous month end who reach 30 inactive days during the month, divided by that starting group. For reactivation, use the first churn date per player and require 30 days of follow-up.

## Revenue and progression

- Sum successful transaction amounts in EUR once per purchase ID. Aggregate sessions and purchases separately before joining to avoid multiplying revenue.
- Monthly conversion is active purchasers / active players. Monthly ARPU is revenue / active players. ARPPU is revenue / distinct buyers. ARPDAU is daily revenue / DAU. Average order value is revenue / purchases. Purchase frequency is purchases / buyers.
- For Q42, include all signups with 30 complete observation days and payments on days 0–29. Include zero spenders.
- RFM uses days since last purchase, transaction count and total spend at the cutoff. Report non-buyers separately.
- Win rate uses completed matches at kickoff level. Compute level duration from successive entry times and show the share still awaiting advancement.
- For Q45 require ordered events within 168 hours of signup, with complete follow-up. For Q50 compare today against the previous 30 complete calendar days, excluding today. Flag absolute z-scores above 3 only when sample standard deviation is positive.
