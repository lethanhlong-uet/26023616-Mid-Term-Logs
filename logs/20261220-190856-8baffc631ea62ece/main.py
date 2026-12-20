a=eval(input())
chan=[]
le=[]
for i in a:
  if i%2==0:
    chan.append(i)
  else:
    le.append(i)
chan=sorted(chan)
le=sorted(le,reverse=True)
lst=[chan+le]
print(lst)