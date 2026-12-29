# Club Dynasty | Gaming Analytics SQL

**Work in progress · Planning and repository setup**

How many new football managers return a week after signing up? Which acquisition channels bring players who stay? This PostgreSQL portfolio project will explore these questions using synthetic data for a fictional free-to-play football management game.

## Scope

The simulation targets 50,000 registrations during 2026. Python will generate events in batches. PostgreSQL will store, validate and aggregate them. All model assumptions are illustrative. No real player data or commercial game metrics are used.

## Reading guide

1. [Business objectives](docs/business_overview.md)
2. [Metric definitions](docs/metrics.md)
3. [50 analysis questions](docs/business_questions.md)
4. [Simulation plan](docs/dataset_plan.md)
5. [Integrity checks](docs/quality_rules.md)

## Repository map

| Path | Purpose |
|---|---|
| config/ | Initial simulation settings |
| src/ | Planned Python generator and loader |
| data/ | Local raw, processed and rejected rows |
| sql/01_schema/ | DDL and constraints |
| sql/02_loading/ | Staging and load statements |
| sql/03_quality/ | Validation queries |
| sql/04_analysis/ | Eight question groups, Q01–Q50 |
| sql/05_performance/ | Query plans and index comparisons |
| tests/ | Python checks |
| reports/ | Reviewed findings and charts |

## Current status

The Python and SQL files outline future work. There is no runnable pipeline or published finding yet. The next step is to verify the Python environment and PostgreSQL connection. Keep local connection settings in an ignored .env file. Commit only the blank credential template.
