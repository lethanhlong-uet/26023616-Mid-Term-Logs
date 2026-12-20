def Bubble_Sort(arr):
  n=len(a)
  for i in range(n-1):
    for j in range(n-1-i):
      if arr[j]>arr[j+1]:
        a[j],arr[j+1]=arr[j+1],a[j]
  return arr      
a=list(map(int,input().split()))
print(*Bubble_Sort(a))