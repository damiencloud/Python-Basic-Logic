a)USING IF else

num=int(input("Enter a number: "))
temp=num
reversed_num=0

if num<0:
    print("Negative numbers cant be palindome")
else:
    while temp>0:
        digit=temp%10
        reversed_num=(reversed_num*10)+digit
        temp=temp//10

    if num==reversed_num:
        print("Palindrome")
    else:
        print("Not palindrome")

b)USING FOR LOOP

num="121"
length=len(num)
is_palindrome=True

for i in range(0,length//2):
    if num[i]!=num[length-1-i]:
        is_palindrome=False
        break

if is_palindrome:
    print("Palindrome")
else:
    print("Not palindrome")

c)USING FUNCTION
 
def is_palindrome(value):
    original_str=str(value)
    reversed_str=""

    for char in original_str:
        reversed_str=char+reversed_str

    if original_str==reversed_str:
        return True
    else:
        return False
    
print(is_palindrome(121))