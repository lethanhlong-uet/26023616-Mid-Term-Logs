n=int(input())
uoc=[]
nguyento=[]
uocnguyento=[]
hopso=[]
for i in range(2,n+1):
  if n%i==0:
    uoc.append(i)
dem=0
for h in range(2,n+1):
  for k in range(1,h+1):
    if h%k==0:
      dem+=1
  if dem==2:
    nguyento.append(h)
for m in nguyento:
  if n%m==0:
    uocnguyento.append(m)
for l in uoc:
  if l not in uocnguyento:
    hopso.append(l)
print(len(hopso))    