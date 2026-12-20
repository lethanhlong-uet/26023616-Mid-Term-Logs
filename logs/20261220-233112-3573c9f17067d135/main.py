nums= eval(input())
res=[]
for i in range(len(nums)):
  dem=0
  for j in range(i+1,len(nums)):
    if nums[j]<num[i]:
      dem+=1
  res.append(dem)
print(res)  