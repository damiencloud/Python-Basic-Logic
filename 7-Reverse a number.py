a)USING IF else

num=1234
rev=0
if num==0:
    print(0)
else:
    while num>0:
        rev=rev*10 + num%10
        num=num//10
print(rev)

b)USING FOR LOOP

n_str="1234"
rev=""
for i in range(len(n_str) -1,-1,-1):
    rev+=n_str[i]
print(int(rev))

c)USING FUNCTION

def reverse_num(n):
    return int(str(n)[::1])
print(reverse_num(1234))