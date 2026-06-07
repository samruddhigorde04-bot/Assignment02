lst = [10, 25, 8, 15, 30]

largest = second_largest = -999999

for i in lst:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i

print("Second largest element =", second_largest)