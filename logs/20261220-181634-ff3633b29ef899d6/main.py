a=eval(input())
lst=[]
for i in range(len(a)):
  lstcon=[a[i]]
  for h in range(i+1,len(a)):
    if a[h]>lstcon[-1]:
      lstcon.append(a[h])
    else:
      for k in range(len(lst(con))):
        if lstcon[k]>=a[h]:
          lstcon[k]=a[h]
          break
  lst.append(lstcon)
max=lst[0]
for i in range(len(lst)):
  if len(lst[i])>len(max):
    max=lst[i]
print(len(max))    
    