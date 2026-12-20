try:
  n=int(input())
  a=list(map(int,input().split()))[:n]
except:
  print('Not found')
  exit()
lst=[]
dem=0
for i in range(len(a)):
  if a[i]==7:
    lst.append(i)
    dem+=1
if dem==0:
  print('Not found')
else:
  print(*sorted(lst,reverse=True))
  