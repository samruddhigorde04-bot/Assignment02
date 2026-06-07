lst = [10, 25, 8, 15, 30]

largest = lst[0]

for i in lst:
    if i < largest:
        largest = i

print("smallest element =", largest)