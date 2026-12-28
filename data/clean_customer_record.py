def clean_customer_record(record):
    clean_name=record["name"].strip().lower()
    initial=clean_name[0]
    modified_price=float(record["price"])
    discounted_price=modified_price-(modified_price*0.15)
    d={"name":clean_name,"initial":initial,"discounted_price":str(discounted_price),"type":type(clean_name)}
    return d

record={"name":" Niladri Das", "price":"170"}
print(record)
print(clean_customer_record(record))
