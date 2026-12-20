a=eval(input())
lst=[]
for x in a:
  moi=[[x]]
  for k in lst:
    if x>k[-1]:
      moi.append(k+[x])
  lst.extend(moi)    
max=lst[0]
for i in range(len(lst)):
  if len(lst[i])>len(max):
    max=lst[i]
print(len(max))    
    