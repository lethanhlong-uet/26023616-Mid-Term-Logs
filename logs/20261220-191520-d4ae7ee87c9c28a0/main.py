a=input()
k=int(input())
max=int(a[0:k])
for i in range(len(a)):
  if int(a[i:k+i])>max:
    max=int(a[i:k+i])
print(max)    
  