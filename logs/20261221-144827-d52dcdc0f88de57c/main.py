n,k=map(int,input().split())
if n==0:
  print('Yes')
else:
  for x in range(100):
    for y in range(100):
      if 2*x+k*y==n:
        print('Yes')
        