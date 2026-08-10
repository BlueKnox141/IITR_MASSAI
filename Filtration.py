import pandas as pd

data = {
  "products": [
    {"id": 1, "title": "iPhone 9", "category": "smartphones", "price": 549, "rating": 4.69, "brand": "Apple"},
    {"id": 2, "title": "iPhone X", "category": "smartphones", "price": 899, "rating": 4.44, "brand": "Apple"},
    {"id": 3, "title": "Samsung Universe 9", "category": "smartphones", "price": 1249, "rating": 4.09, "brand": "Samsung"},
    {"id": 4, "title": "OPPOF19", "category": "smartphones", "price": 280, "rating": 4.3, "brand": "OPPO"},
    {"id": 5, "title": "Huawei P30", "category": "smartphones", "price": 499, "rating": 4.57, "brand": "Huawei"},
    {"id": 6, "title": "MacBook Pro", "category": "laptops", "price": 1749, "rating": 4.57, "brand": "Apple"},
    {"id": 7, "title": "Samsung Galaxy Book", "category": "laptops", "price": 1499, "rating": 4.25, "brand": "Samsung"},
    {"id": 8, "title": "Microsoft Surface Laptop 4", "category": "laptops", "price": 1499, "rating": 4.43, "brand": "Microsoft"},
    {"id": 9, "title": "Infinix INBOOK", "category": "laptops", "price": 1099, "rating": 4.13, "brand": "Infinix"},
    {"id": 10, "title": "HP Pavilion 15-DK1056WM", "category": "laptops", "price": 1099, "rating": 4.43, "brand": "HP"}
  ]
}


def filter_products(data, category, min_rating):
    filtered=[
        product
        for product in data["products"]
        if product["category"] == category and product["rating"] >= min_rating
    ]
    return pd.DataFrame(filtered)

if __name__ == "__main__":
    result_df = filter_products(data, "smartphones", 4.5)
    result_df.to_csv("filtered_products.csv", index=False)
    print(result_df)
