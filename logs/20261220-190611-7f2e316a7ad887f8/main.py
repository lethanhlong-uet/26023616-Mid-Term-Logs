n=int(input())
lst=[]
for i in range(n):
  b=input().strip()
  lst.append(b)
if lst[0]=='Nemo':
  print(lst[-1],'and',lst[1])
elif lst[-1]=='Nemo':
  print(lst[-2],'and',lst[0])
else:
  print(lst[lst.index("Nemo")-1],'and',lst[lst.index('Nemo')+1])