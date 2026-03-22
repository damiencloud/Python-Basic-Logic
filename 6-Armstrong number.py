a)USING IF else

num=153
order=len(str(num))
sum_val=0
temp=0

while temp>0:
    sum_val+=temp%10 ** order
    temp=temp//10

if num==sum_val:
    print("Armstrong")
else:
    print("Not armstrong")

b)USING FOR LOOP

n_str="153"
total=0
for n in n_str:
    total+= int(n) ** len(n_str)
print("Armstrong" if total==int(n_str) else "Not")

c)USING FUNCTION

def is_armstrong(n):
    num_str=str(n)
    power=len(num_str)
    total_sum=0

    for digit_char in num_str:
        digit=int(digit_char)
        total_sum+=(digit ** power)

    return total_sum==n
print(is_armstrong(153))