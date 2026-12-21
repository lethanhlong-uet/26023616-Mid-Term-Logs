n,k=map(int,input().split())
def khong(n,k):
  if n==0:
    return('YES')
  for x in range(600):
    for y in range(600):
      if 2*x+k*y==n and k!=2:
        return('YES')  
  return('NO')      
print(khong(n,k))        