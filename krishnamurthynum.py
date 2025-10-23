import math

n=int(input("Enter .a no.: "))
temp=n
sum=0

while temp>0:
    digit = temp%10
    sum += math.factorial(digit)
    temp//=10

if(sum==n):
    print("krishnamurthy")

else:
    print("Not")
