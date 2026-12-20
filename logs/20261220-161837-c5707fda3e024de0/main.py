def count_occurrences(arr,x):
  dem=0
  for i in range(len(arr)):
    if arr[i]==x:
      dem+=1
  return dem    
a=list(map(int,input().split()))
x=int(input())
print(count_occurrences(a,x))