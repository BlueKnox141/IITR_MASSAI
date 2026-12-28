# Python exercises for data analytics

Small Python exercises on customer records, sales, product filtering and text processing. Start with the sales example, then follow a topic below.

## Try the sales example

Run from the repository root with Python 3.

```sh
python main.py
```

[main.py](main.py) uses [store_utils.py](store_utils.py) to calculate the mean, median and total of seven sales. It also compares a 10% discount with the original price.

## Exercises

| Topic | Examples |
| --- | --- |
| Customer data | [Clean a record](data/clean_customer_record.py) and [combine order amounts by customer ID](data/customer_records.py). |
| Product filtering | [Filter by category and rating](data/filtration.py) and inspect the [sample output](filtered_products.csv). |
| Python fundamentals | [Value inventory](fundamentals/inventory.py), [calculate a receipt](fundamentals/coffee_shop_receipt.py) and [classify transaction amounts](fundamentals/transactions.py). |
| Text processing | [Tokenise a sentence](text/tokenise_and_flag.py) and compare [cosine similarity](text/cosine_similarity.py) with an [alternative implementation](text/cosine_similarity_2.py). |
| API exercises | Explore [mock responses](api/mock_api.py), [draft replies](api/model_api.py) and [incident triage](api/incident_triage.py). |

## Recreate the product filter

From the repository root, use a Python environment with pandas installed.

```sh
python -m pip install pandas
python data/filtration.py
```

This writes `filtered_products.csv` in the current working directory. The example keeps smartphones with a rating of 4.5 or higher.
