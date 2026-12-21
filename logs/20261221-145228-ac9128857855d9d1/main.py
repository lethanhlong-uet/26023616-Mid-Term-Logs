n,k=map(int,input().split())
def khong(n,k):
  if n==0:
    return('YES')
  for x in range(500):
    for y in range(500):
      if 2*x+k*y==n:
        return('YES')  
  return('NO')      
print(khong(n,k))        