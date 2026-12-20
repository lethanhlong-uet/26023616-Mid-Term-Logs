n = int(input())
t = int(input())
ngay_trong_thang = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if 1 <= t <= 12 and 1 <= n <= ngay_trong_thang[t]:
  so_ngay = n
  for i in range(1, t):
    so_ngay += ngay_trong_thang[i]
  print(so_ngay)
else:
  print("invalid")