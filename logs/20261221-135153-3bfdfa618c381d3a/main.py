a,b=map(int,input().split())
uoca=0
uocb=0
for i in range(1,a):
  if a%i==0:
    uoca+=i
for i in range(1,b):
  if b%i==0:
    uocb+=i
if a==uocb and b==uoca:
  print('true')
else:
  print('false')