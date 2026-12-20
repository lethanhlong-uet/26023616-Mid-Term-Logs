nhan=['A','B','C','D']
ds=[]
for i in range(4):
  tu=input().strip()
  ds.append((tu[0].lower(),tu,nhan[i]))
ds.sort()
kq=[]
for a,b,chu in ds:
  kq.append(chu)
print(' '.join(kq))  