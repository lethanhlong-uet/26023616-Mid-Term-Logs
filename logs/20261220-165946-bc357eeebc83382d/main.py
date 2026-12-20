a=list(map(int,input().split()))
X=int(input())
lst=[]
for i in range(len(a)):
  for h in range(i+1,len(a)):
    if a[i]+a[h]==X:
     if (a[i],a[h]) not in lst:
       lst.append((a[i],a[h]))
print(len(lst))       