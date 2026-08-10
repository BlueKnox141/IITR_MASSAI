def parse_records(raw_records):

    customer_ids=[]
    totals=[]
    for records in raw_records:
        parts=records.replace(" ", "").lower().split("|")
        customer_id=parts[0].split(":")[1]
        amount_str=parts[2].split(":")[1]
        amount=float(amount_str.replace("$", "").replace(",", "").strip())

        if customer_id in customer_ids:
            index=customer_ids.index(customer_id)
            totals[index] += amount
        else:
            customer_ids.append(customer_id)
            totals.append(amount)
    
    highest_index=totals.index(max(totals))
    topmost_customer=customer_ids[highest_index]
    top_amount=totals[highest_index]
    return topmost_customer, top_amount
    pass

if __name__ == "__main__":
    raw_records = [
        "customer_id: C001|category:Electronics|amount: $1,200.50",
        "customer_id: C002|category:Clothing|amount: $350.00",
        "customer_id: C003|category:Electronics|amount: $890.75",
        "customer_id: C001|category:Furniture|amount: $450.25",
        "customer_id: C002|category:Electronics|amount: $1,100.00"
        ]

    print(parse_records(raw_records))
