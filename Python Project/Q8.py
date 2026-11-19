"""for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()"""

# Factorial
"""n=int(input("Enter the number"))
s=1;
for i in range(1,n+1):
    s*=i
print(s)"""

# Prime
def isprime(n):
    s=1;k=1
    if(n<0):
       return False
    for i in range(2,int(n**0.5)+1):
       if(n%i==0):
           k=0
           break
    if(k==0):
      return False
    else:
      return True
n=int(input("Enter the number: "))
print(isprime(n))
