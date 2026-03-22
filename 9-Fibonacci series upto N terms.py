a)USING IF else

n=5
a,b=0,1
if n<=0:
    print("Enter positive number")
elif n==1:
    print(a)
else:
    while n>0:
        print(a)
        a,b=b,a+b
        n-=1

b)USING FOR LOOP


a,b=0,1
for _ in range(5):
    print(a)
    a,b=b,a+b

c)USING FUNCTION

def fib(n):
    seq=[]
    a,b=0,1

    for _ in range(n):
        seq.append(a)
        a,b=b,a+b
    return seq