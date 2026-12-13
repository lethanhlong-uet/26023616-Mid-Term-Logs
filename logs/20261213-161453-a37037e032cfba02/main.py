N,M=map(int,input().split())
so=list(map(int,input().split()))
n=0
while n<=N-M:
  lst=[]
  for i in range(n,n+M):
    lst.append(so[i])
  print(min(lst),end=' ')  
