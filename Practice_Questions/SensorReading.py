readings = [22.5, IndexError, 23.1, -999, 24.0, "NA", 25.5]
total = 0
count = 0

for value in readings:
    if value == -999:
        break
    
    try:
        total += value
        count += 1
    except TypeError:
    
        continue

if count > 0:
    avg = total / count
    print("Average =", avg)
else:
    print("No valid readings")
