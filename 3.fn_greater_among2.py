def greater_number(num1,num2):
    if num1>num2:
        return num1
    else:
        return num2
    
a=int(input("enter first number:"))
b=int(input("enter second number:"))

print("Greater number is", greater_number(a, b))