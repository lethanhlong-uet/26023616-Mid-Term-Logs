a=list(input().split().lower())
dct={}
for i in a:
  dct[i]=dct.get(i,0)+dct[i]
print(dct)  