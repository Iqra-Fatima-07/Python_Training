items = ["rice", "sugar", "expired", "oil", "salt"]

for item in items:
    
    if item == "sugar":
        print("Out of stock → Skipping:", item)
        continue   #skip this item
    
    if item == "expired":
        print("Expired item found → Stop scanning")
        break   #stop loop
    
    print("Processing item:", item)