import dagster as dg

@dg.asset
def raw_numbers():
    return [1,2,3,4,5]

@dg.asset
def doubled_numbers(raw_numbers):

    return [n * n for n in raw_numbers]

@dg.asset
def total_numbers(doubled_numbers):

    return sum(doubled_numbers)

@dg.asset
def tripled_numbers(raw_numbers):
    return [n * 3 for n in raw_numbers]

@dg.asset
def grocery_list(context: dg.AssetExecutionContext):
    items = ["rice", "dal", "oil", "salt"]
    context.log.info(f"Built grocery list with {len(items)} items")
    context.add_output_metadata({"item_count": len(items)})
    return items

defs = dg.Definitions(assets=[raw_numbers, doubled_numbers,total_numbers,tripled_numbers,grocery_list])