a=input().split()
dct={}
for i in a:
  dct[i]=dct.get(i,0)+1
print(dct)  