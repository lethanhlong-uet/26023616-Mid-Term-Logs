arr = list(map(int, input().split()))

dem = {}
for x in arr:
    if x in dem:
        dem[x] += 1
    else:
        dem[x] = 1

y = 0
for x in dem:
    cnt = dem[x]
    if cnt > x:
        y += cnt - x
    elif cnt < x:
        y += cnt

print(y)