
def check_number(num):
    if num>0:
        return "positive number"
    elif num<0:
        return "negative number"
    else:
        return "zero"

print(check_number(10))
print(check_number(-3))
print(check_number(0))