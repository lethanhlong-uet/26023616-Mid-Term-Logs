arr = list(map(int, input().split()))

dem = {}
for x in arr:
    if x in dem:
        dem[x] += 1
    else:
        dem[x] = 1

res = 0
for x in dem:
    if x + 1 in dem:
        tong = dem[x] + dem[x + 1]
        if tong > res:
            res = tong

print(res)