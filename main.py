import store_utils

sales=[1200.0, 850.5, 2100.0, 975.0, 1400.0, 630.0, 1850.0]

summarize=store_utils.summarize_sales(sales)
print(f"Mean: {summarize['mean']}, Median: {summarize['median']}, Total: {summarize['total']}")

discounted=store_utils.apply_discount(1200.0, 10)
print(f"Price after 10% discount: {discounted}")

no_discount=store_utils.apply_discount(1200.0)
print(f"Price without discount: {no_discount}")
