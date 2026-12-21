a=input().split()
dct={}
for i in a:
  dct[i]=dct.get(i,0)+1
dct=sorted(dct)
for i,h in dct.items():
  print(i,':',h)
  
  