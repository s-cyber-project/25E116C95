# Write a program that will take temp in C and change to F  (F=((9/5)*C)+32)

"""n=int(input("Enter F: "))
k=(n-32)*(5/9)
print(k)

m=int(input("Enter C: "))
l=((9/5)*m)+32
print(l)"""

# Write a program that will take principal,rate of interest and time from user and Calc SI

"""n=float(input("Enter principal: "))
m=float(input("Enter rate of interest: "))
k=float(input("Enter time: "))
print("SI: ",(n*m*k)/100)"""

# WAP that takes student marks as input from user and find the grade based on the conditions if marks > 90 == "O" , marks in (81 to 90) == "A", marks in (71 to 80) == "B", marks (61 to 70) == "C" , (51,60) == "D", (marks<50) == "F"

"""n=int(input("Enter mark: "))
if(n>=90):
    print("O")
elif(n>=80):
    print("A")
elif(n>=70):
    print("B")
elif(n>=60):
    print("C")
elif(n>=50):
    print("D")
else:
    print("F")"""

# WAP to given character is vowel, consonant, digit, special character

"""n=input("Enter character: ")
n=n[0]
if(n.isalpha):
    if(n in "aeiouAEIOU"):
        print("VOWEL")
    else:
        print("CONSONANT")
elif(n.isdigit):
    print("DIGIT")
else:
    print("SPECIAL CHARACTER")"""

# Sum of all odd number between 1 to a

"""a=int(input("Enter a: "))
s=0;
for i in range(1,a+1,2):
    s+=i
print(s)"""

# Sum of all cube between 1 to a

"""a=int(input("Enter a: "))
s=0;
for i in range(1,a+1):
    s+=i**3
print(s)"""

# Cube of a

"""a=int(input("Enter a: "))
s=1;
for i in range(3):
    s*=a
print(s)"""

# All even numbers

"""i=2
while(i<=100):
    print(i)
    i+=2"""