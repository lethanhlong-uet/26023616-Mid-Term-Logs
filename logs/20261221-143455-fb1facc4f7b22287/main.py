a=input().split()
dct={}
for i in a:
  dct[i]=dct.get(i,0)+1
dct=sorted(dct.items())
for i,h in dct:
  print(i+':'+str(h))
  
  