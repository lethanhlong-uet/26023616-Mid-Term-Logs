n=int(input())
side=input()
lstL=[]
lstR=[]
k=n
for i in range(1,n+1):
  if i%13==0:
    k+=1
for i in range(1,1+k):    
  if i%2==0:
    if i%13!=0:
      lstR.append(i)
  else:
    if i%13!=0:
      lstL.append(i)
if side=='L':
  print(lstL[-1])
elif side=='R':
  print(lstR[-1])
    