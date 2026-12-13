N,M=map(int,input().split())
so=list(map(int,input().split()))
lst=[]
n=0
while n<M:
  n=0
  for i in range(n,n+M):
    lst.append(so[i])
  print(min(lst),end=' ')  
