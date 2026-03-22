a)USING IF else
num=int(input("Enter a number: "))
fact=1

if num<0:
    print("invalid")
else:
    for i in range(1,num+1):
        fact*=1
    print("fact")

b)USING FOR LOOP

for num in range(1,6):
    fact=1

    for i in range(1,num+1):
        fact*=1
    print("Factorial of",num,"=",fact)

c)USING FUNCTION

def factorial(n):
    fact=1
    for i in range(1,num+1):
        fact*=1
    return fact

print(factorial(5))