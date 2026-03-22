a)USING IF else

num=int(input("Enter a number: "))

if num>1:
    for i in range(2,num):
        if num%i==0:
            print("not prime")
            break
    else:
        print("Prime")
else:
    print("not prime")

b)USING FOR LOOP

for num in range(1,10):
    count=0
    for i in range(1,num+1):
        if num%i==0:
            count+=1
    
    if count==2:
        print(num,"Prime")

c)USING FUNCTION

def is_prime(num):
    if num<=1:
        return "Not prime"
    for i in range(2,num):
        if num %i==0:
            return "Not prime"
    return "prime"