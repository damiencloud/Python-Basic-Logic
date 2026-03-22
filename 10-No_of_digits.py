a)USING IF else

num=98765
count=0
if num==0:
    count=1
else:
    while num > 0 :
        count+=1
        num=num//10
print(count)

b)USING FOR LOOP

num_str="98765"
count=0
for digit in num_str:
    count+=1
print(count)

c)USING FUNCTION

def count_digits(n):
    return len(str(abs(n)))
print(count_digits(98765))