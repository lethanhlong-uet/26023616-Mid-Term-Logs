n=int(input())
uoc=[]
nguyento=[]
uocnguyento=[]
hopso=[]
for i in range(2,n):
  if n%i==0:
    uoc.append(i)
dem=0
for h in range(2,n):
  for k in range(1,h+1):
    if h%k==0:
      dem+=1
  if dem==2 and n%h==0 :
    nguyento.append(h)
for l in uoc:
  if l not in nguyento:
    hopso.append(l)
if n>1:
  print(len(hopso))
else:
  print('0')