a)USING IF else

num=123
total=0

if num<0:
    print("Invalid")
else:
    while num>0:
        total+=num%10
        num=num//10
    print(total)


b)USING FOR LOOP

num=456
total=0

for digit in num:
    total+=int(digit)
print(total)

c)USING FUNCTION
def sum_digits(n):
    total=0
    n=abs(n)

    while n>0:
        remainder=n%10
        total+=remainder
        n=n//10

    return total
print(sum_digits(123)) 