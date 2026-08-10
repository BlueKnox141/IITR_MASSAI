def process_transactions(transactions):
    for i in transactions:
        if i>= 5000 and i <= 50000:
            print(f"Amount: ${i}, Status: review_required")
        elif i > 0 and i < 5000:
            print(f"Amount: ${i}, Status: low_risk")
        elif i == 0:
            print(f"Processing stopped: System error detected at amount ${i}")
            break
        else:
            if i < 0:
                print(f"Skipping invalid amount: -${(abs(i))}")
            else:
                print(f"Skipping invalid amount: ${i}")
            continue

transactions=[1000, 6000, -2000, 70000, 3000, 15000, 25000, 0, 28000]
process_transactions(transactions)
