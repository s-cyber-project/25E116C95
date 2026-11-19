name=input("Enter the name: ")
enc="";k=int(input("Enter a key: "))
for i in name:
    enc+=chr(ord(i)+k)
md=" "
for i in enc:
    md+=chr(ord(i)-k)
print(enc+" "+md)