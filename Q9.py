a,b=0,1
n=int(input("Enter the n: "))
# print(a,b,end=" ")
c=0
for i in range(2,n):
    c=a+b;
    # print(c,end=" ")
    a,b=b,c;
print()
print(c)