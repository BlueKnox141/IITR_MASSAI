coffee_price = float(input("Item Price: "))
tax_rate = 0.08
tax_amount = coffee_price * tax_rate
total_price = coffee_price + tax_amount

if coffee_price >= 5.00:
    print("Premium Order")
    print(f"Base price: ${coffee_price:.2f}")
    print(f"Tax amount: ${tax_amount:.2f}")
    print(f"Final total: ${total_price:.2f}")

elif coffee_price >= 2.00 and coffee_price < 5.00:
    print("Standard Order")
    print(f"Base price: ${coffee_price:.2f}")
    print(f"Tax amount: ${tax_amount:.2f}")
    print(f"Final total: ${total_price:.2f}")

else:
    print("Budget Order")
    print(f"Base price: ${coffee_price:.2f}")
    print(f"Tax amount: ${tax_amount:.2f}")
    print(f"Final total: ${total_price:.2f}")
