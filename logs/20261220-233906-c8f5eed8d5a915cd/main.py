nhan=['A','B','C','D']
ds=[]
for i in range(4):
  tu=input().strip()
  ds.append((tu.lower(),nhan[i]))
ds.sort()
kq=[]
for tu, chu in ds:
  kq.append(chu)
print(' '.join(kq))  