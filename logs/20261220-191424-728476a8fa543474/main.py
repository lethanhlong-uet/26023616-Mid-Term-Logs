a=input()
k=int(input())
max=int(a[0:k+1])
for i in range(len(a)):
  if int(a[i:k+i+1])>max:
    max=int(a[i:k+i+1])
print(max)    
  