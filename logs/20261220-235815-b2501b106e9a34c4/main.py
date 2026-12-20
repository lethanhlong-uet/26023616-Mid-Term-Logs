n = int(input())
best = []
curr = []

for x in range(1, n):
    # Kiểm tra xem x có phải hợp số không
    la_hop_so = False
    if x >= 4:
        for i in range(2, x):
            if x % i == 0:
                la_hop_so = True
                break

    if la_hop_so == True:
        curr.append(x)
        if len(curr) > len(best):
            best = curr[:]
    else:
        curr = []
kq=[]
for x in best:
  kq.append(str(x))
print(', '.join(kq))  