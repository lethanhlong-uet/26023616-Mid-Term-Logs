n=int(input())
side=input()
if side =='L':
  m=(n+1)//2
  print(2*m-1+2*((m+5)//12))
else:
  m=n//2
  print(2*m+2*((m-1)//12))
  