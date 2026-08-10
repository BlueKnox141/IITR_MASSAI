import statistics

def summarize_sales(sales_list):
    if len(sales_list)==0:
        return {"mean":0, "median":0, "total":0}
    return {"mean": round(statistics.mean(sales_list), 2), "median": round(statistics.median(sales_list), 2), "total": round(sum(sales_list), 2)}
    pass

def apply_discount(price, discount_pct=0):
    if discount_pct==0:
        return price
    return price-(price*(0.01*discount_pct))
    pass
