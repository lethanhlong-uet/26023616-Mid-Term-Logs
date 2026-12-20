n=int(input())
a=list(map(int,input().split()))[:n]
for i in range(len(a)):
  if a[i]==7:
    print(i,end=' ')