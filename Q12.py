"""def mms(list):
    mx=mn=list[0];s=0;
    for i in list:
        if(mx<=i):
            mx=i
        if(mn>=i):
            mn=i
        s+=i
    return mx,mn,s/len(list)
list=[1,2,3,4];c=0
mx,mn,avg=mms(list)
for i in list:
    if(i>=avg):
        c+=1
print(mx,mn,c)"""

n=[0,1,2,3,4,5]
t=4 ;c=0
""" for i in r:
     if(i==t):
         print("Found")
         c=1
         break
 if(c==0):
     print("Not Found")"""
l=0;r=len(n)-1
while(l<=r):
    m=((r-l)//2)+l
    if(n[m]==t):
        print(m)
        break
    elif(n[m]<t):
        l=m+1
    else:
        r=m-1
else:
    print("Not Found")
