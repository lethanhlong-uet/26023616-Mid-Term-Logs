try:
  n=int(input())
except:
  print('Not found')
a=list(map(int,input().split()))[:n]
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
  