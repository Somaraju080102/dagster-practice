
# Dagster Learning

## Day 1
- Asset: a thing the pipeline produces, written as a Python function with @asset
- Dependency: put the upstream asset's name as an argument
- Materialize: build the asset now (like `make target`)
- Definitions: the front door, lists everything Dagster should see
- Outputs aren't shown by default: use context.log or add_output_metadata
