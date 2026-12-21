n,k=map(int,input().split())
def khong(n,k):
  if n==0:
    return('NO')
  for x in range(100):
    for y in range(100):
      if 2*x+k*y==n:
        return('YES')
  return('NO')      
print(khong(n,k))        