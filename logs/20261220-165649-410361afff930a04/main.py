a=list(map(int,input().split()))
X=int(input())
lst=[]
for i in range(len(a)):
  for h in range(i+1,len(a)):
    if i+h==X:
     if lst[i] in not lst:
       lst.append((i,h))
print(len(lst))       