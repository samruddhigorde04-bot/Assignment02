def check_vote(age):
    if age >= 18:
        return "Eligible to vote"
    else:
        return "Not eligible to vote"

a=int(input("enter the age:"))

print(check_vote(a))