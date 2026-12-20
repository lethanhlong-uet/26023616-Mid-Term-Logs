def binary_search(arr,target):
  left,right=0,len(arr)-1
  while left<=right:
    mid=(left+right)//2
    if arr[mid]==target:
      return mid +1
    elif arr[mid]<target:
      left=mid+1
    else:
      right=mid-1
  return -1
lst=list(map(int,input().split()))
k=int(input())
print(binary_search(lst,k))
  
  