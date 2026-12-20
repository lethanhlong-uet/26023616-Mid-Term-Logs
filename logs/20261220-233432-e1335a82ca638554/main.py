nums= eval(input())
m=int(input())
res=0
for i in range(len(nums)):
  tong=0
  for j in range(i,len(nums)):
    tong=(tong+nums[j])%m
    if tong>res:
      res=tong
print(res)      