# Dagster Learning

My hands-on journey learning Dagster from scratch, one day at a time.
Environment: GitHub Codespaces, Python, Dagster, DuckDB.

## Run it

```bash
pip install dagster dagster-webserver
mkdir -p dagster_home && export DAGSTER_HOME=$(pwd)/dagster_home
dagster dev -f day1.py        # swap the filename for any day
```

Then open the UI on port 3000.

## Progress

| Day | Topic | File |
|-----|-------|------|
| 1 | Assets, dependencies, UI, logs and metadata | `day1.py`, `day1_hw.py` |
| 2 | Failures, retries, re-execute from failure | `day2.py`, `day2_hw.py` |

## Handbook (in my own words)

### Day 1: Assets
- **Asset**: a thing the pipeline produces (table, file, report), written as a Python function with `@dg.asset`.
- **Dependency**: put the upstream asset's name as a function argument. Like a Makefile target listing what it needs.
- **Materialize**: build the asset now.
- **Definitions**: the front door. If an asset isn't listed here, Dagster can't see it.
- **Outputs aren't shown by default**. Dagster is a control room, not a data viewer. To see values:
  - `context.log.info(...)` for run logs
  - `context.add_output_metadata({...})` for the asset page
  - or read the stored files in `dagster_home/storage`
- Always `return` the value from an asset. Logging is for humans, returning is for the next asset.

### Day 2: Failures
- If an asset fails, downstream assets are **skipped**, not run on bad data.
- **Re-execute from failure** reruns only the failed asset and what's after it. Saves time on slow upstream steps.
- **RetryPolicy** is for temporary problems (network, timeouts). Never for logic bugs.
- **dg.Failure** lets me fail with a description and metadata, like writing the ticket note inside the pipeline.
- Log levels: `info` (normal), `warning` (suspicious), `error` (broken).

## Analogies I use
- Asset thinking: "I want tea. Tea needs hot water and leaves", not "boil, add, pour".
- Dagster is the control room and CCTV. The warehouse (DuckDB, later) is where the data actually lives.
- Failure handling is a kitchen at rush hour: find the burnt dish, don't serve what depends on it, remake only that one.

## Up next
- Day 3: API to pandas to DuckDB (real weather data)
