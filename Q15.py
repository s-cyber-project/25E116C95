import copy
"""# Shallow Reference Copy
l1=[7,8,9,0]
# l2=l1.copy()
# l2=list(l1)
l2=l1[:]
print(l2)
print(l1)
l1[2]=4
print(l1)
print(l2)"""

# Deep Copy
l1=[[1,2,3],[4,5,6],[7,8,9]]
print(l1)
# l2=[k for k in l1[1] if k%2==0]
l2=l1
l3=l1.copy()
l4=copy.deepcopy(l1)
l2[1]=[8,9,0]
print(l1)
l3[2][1]=83
print(l1)
l4[1][2]=90
print(l1)