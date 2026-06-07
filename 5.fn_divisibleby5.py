def check_devisible(num):
    if num%5==0:
        return "divisible by 5"
    else:
        return "not divisible by 5"
    
a=int(input("enter the number:"))
print(check_devisible(a))
