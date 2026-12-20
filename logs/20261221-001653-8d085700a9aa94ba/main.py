s = input()
nums = []
so_hien_tai = ""

for ch in s:
    if ch.isdigit():
        so_hien_tai += ch
    else:
        if so_hien_tai != "":
            nums.append(int(so_hien_tai))
            so_hien_tai = ""
if so_hien_tai != "":
    nums.append(int(so_hien_tai))

if len(nums) > 0:
    tong = 0
    for x in nums:
        tong += x
    tb = tong / len(nums)
    if tb==int(tb):
      tb=int(tb)
    else:
      tb=round(tb,2)
    print(tong,tb)  