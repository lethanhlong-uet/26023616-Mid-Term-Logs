a=list(map(int,input().split()))
lst=[]
for i in range(len(a)):
  lstcon=[a[i]]
  for h in range(i+1,len(a)):
    if a[i]<a[h]:
      lstcon.append(a[h])
  lst.append(lstcon)
max=lst[0]
for i in range(len(lst)):
  if len(lst[i])>max:
    max=lst[i]
print(max)    
    