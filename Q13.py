"""s="Hello World"
print(s.upper())
print(s.lower())
print(s.capitalize())
print(s.replace("o","e"))
print(s.join(["wer","ty"]))"""

"""s="data privacy is quite important"
c=0
for i in s:
    if(i in "aeiouAEIOU"):
        c+=1
print(c)"""

"""s=1231
print(int(s))
print(oct(s)[2:])
print(hex(4113)[2:])
print(bin(s)[2:])
print(int("1ac0",16))"""

# a='b'
# print(ord('▽'))
# print(ord('😁'))
# print(ord("₹"))
# print(ord("❁"))
# print(chr(128520))

n=input("Enter your name: ")
for i in n:
    print(i,":",ord(i))
