marks = {
    "Amit": 85,
    "Riya": 92,
    "Neha": 88
}

highest = max(marks, key=marks.get)

print("Student with highest marks:", highest)
print("Marks:", marks[highest])