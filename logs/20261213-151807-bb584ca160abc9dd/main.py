a,b=map(int,input().split())
tong=0
for i in range(a,b+1):
  k=0
  for x in range(1,i+1):
    if i%x==0:
     k+=1
  if k==2:
    tong+=i
print(tong)        
    