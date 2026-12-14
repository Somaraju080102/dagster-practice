import dagster as dg

@dg.asset
def raw_numbers():
    return [1,2,3,4,5]

@dg.asset
def doubled_numbers(raw_numbers):
    return [n * n for n in raw_numbers]

@dg.asset
def total_numbers(context: dg.AssetExecutionContext,doubled_numbers):

    context.log.info(f"Doubled numbers: {doubled_numbers}")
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

@dg.asset
def temperatures_c():

    return [30, 35, 28]

@dg.asset
def temperatures_f(temperatures_c):

    return [c * 9/5 + 32 for c in temperatures_c]

@dg.asset
def max_Temp(context: dg.AssetExecutionContext,temperatures_f):

    context.log.info(f"Max Temperature is :{max(temperatures_f)}")


defs = dg.Definitions(assets=[raw_numbers, doubled_numbers,total_numbers,tripled_numbers,grocery_list,temperatures_c,temperatures_f,max_Temp])