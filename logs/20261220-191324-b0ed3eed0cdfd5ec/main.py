a=int(input())
k=int(input())
max=a[0:k+1]
for i in range(len(a)):
  if a[i:k+i+1]>max:
    max=a[i:k+i+1]
print(max)    
  