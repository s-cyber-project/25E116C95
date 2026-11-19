# WAF that will find greatest among 3 numbers

"""def great(a,b,c):
    if(a>b and a>c):
        print(a)
    elif(b>c):
        print(b)
    else:
        print(c)
great(4,3,3)"""

"""# WAP 5 number from user to calculate the max,min and avg then function return
def mms():
    a=int(input("Enter number: "))
    mx=mn=a;s=a
    for i in range(4):
        a=int(input("Enter number: "))
        if(mx<=a):
            mx=a
        if(mn>=a):
            mn=a
        s+=a
    return mx,mn,s

 # Square of a number
def sq(a):
    return a*a

#New
def area(r,pi=3.14):
    return r*r*pi

def int(n,k):
    print(f"My name is {n} I have {k} job")"""

a=int(input("Enter the 1st number: "))
b=int(input("Enter the 2nd number: "))
c=int(input("Enter the 3rd value: "))
def disc(a,b,c):
    d=(b**2)-(4*a*c)
    if(d>=0):
       print("Real")
    else:
        print("Imaginary")
disc(a,b,c)