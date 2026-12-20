a=eval(input())
lst=[]
for i in range(len(a)):
  lstcon=[]
  for h in range(len(a)-1):
    if a[h]<a[h+1]:
      lstcon.append(a[h])
  lst.append(lstcon)
max=lst[0]
for i in range(len(lst)):
  if len(lst[i])>len(max):
    max=lst[i]
print(len(max)+1)    
    