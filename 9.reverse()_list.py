lst = [10, 25, 8, 15, 30]

rev = []

for i in range(len(lst)-1, -1, -1):
    rev.append(lst[i])

print("Reversed list =", rev)