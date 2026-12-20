def nhieunhat(arr):
  nhat=arr.count(arr[0])
  somnhat=arr.index(arr[0])
  sodcchon=arr[0]
  for i in range(len(arr)):
    if arr.count(arr[i])>nhat or arr.count(arr[i])==nhat and arr.index(arr[i])<somnhat:
      sodcchon=arr[i]
      nhat=arr.count(arr[i])
      somnhat=arr.index(arr[i])
  return (sodcchon, "xuat hien nhieu nhat, som nhat", nhat, "lan")    
arr=list(map(int,input().split()))
print(nhieunhat(arr))