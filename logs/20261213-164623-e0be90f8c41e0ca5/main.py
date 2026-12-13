n=int(input())
side=input()
lstL=[]
lstR=[]
for i in range(1,n+1):
  if i%2==0:
    if i%13==0:
      n+=1
    else:
      lstR.append(i)
  else:
    if i%13==0:
      n+=1
    else:
      lstL.append(i)
if side=='L':
  print(lstL[-1])
elif side=='R':
  print(lstR[-1])
    