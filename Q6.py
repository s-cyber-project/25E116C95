x=int(input("Enter the number"))
bill=0;
if(0<=x<=50):
    bill=x*2.9
elif(50<x<=100):
    bill=(50*2.9)+(x-50)*3.9
elif(100<x<=200):
    bill=(50*2.9)+(50*3.9)+(x-100)*4.9
else:
    bill=(50*2.9)+(50*3.9)+(100*4.9)+(x-200)*5.9
print(bill)