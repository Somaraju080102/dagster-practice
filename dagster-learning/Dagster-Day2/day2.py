import dagster as dg

@dg.asset
def raw_orders():
    #return []   # empty on purpose, to simulate a bad data pull
    return ["order1","order2","order3"] # Now fixed by adding some data to the list

@dg.asset
def validated_orders(context: dg.AssetExecutionContext, raw_orders):
    if len(raw_orders) == 0:
        raise Exception("No orders received, refusing to continue")
    context.log.info(f"{len(raw_orders)} orders validated")
    return raw_orders

@dg.asset
def daily_report(validated_orders):
    return f"Report for {len(validated_orders)} orders"

import random

@dg.asset(retry_policy=dg.RetryPolicy(max_retries=3, delay=2))
def flaky_api(context: dg.AssetExecutionContext):
    roll = random.random()
    context.log.info(f"Roll was {roll:.2f}")
    if roll < 0.7:
        raise Exception("API timeout")
    return {"status": "ok"}

@dg.asset
def api_pull(context: dg.AssetExecutionContext):
    rows = []   # pretend the API returned nothing
    if not rows:
        context.log.warning("API returned zero rows, check upstream source")
        raise dg.Failure(
            description="API returned no rows",
            metadata={
                "url": "https://api.example.com/data",
                "hint": "Check if the source system had an outage",
            },
        )
    return rows

defs = dg.Definitions(assets=[raw_orders, validated_orders, daily_report,flaky_api,api_pull])