a)USING IF else

a,b,c=10,20,30
if a>=b and a>=c:
    print(a)
elif b>=c and b>=c:
    print(b)
else:
    print(c)

b)USING FOR LOOP

nums=[10,20,30]
largest=nums[0]

for n in nums:
    if n>largest:
        largest=n
print(largest)

c)USING FUNCTION

def find_max(a,b,c):
    return max(a,b,c)

print(find_max(10,20,30))