votes = ["A", "B", "A", "C", "A", "B", "A"]

count_A = votes.count("A")

total = len(votes)

percentage = (count_A / total) * 100

print("Votes for A:", count_A)
print("Percentage of votes for A:", percentage, "%")