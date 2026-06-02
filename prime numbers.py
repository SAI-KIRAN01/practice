from math import sqrt
n = int(input())
fc = 0
for i in range(1,int(sqrt(n))+1):
    if n%i==0:
        fc+=1
if fc==1:
    print("prime")
else:
    print("not prime")
