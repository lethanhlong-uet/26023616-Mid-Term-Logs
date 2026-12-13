N,M=map(int,input().split())
so=list(map(int,input().split()))
n=0
while n<=N-M:
  lst=[]
  for i in range(n,n+M):
    lst.append(so[i])
  n+=1  
  print(min(lst),end=' ')  
