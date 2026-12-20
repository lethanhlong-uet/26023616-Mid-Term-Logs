a = list(map(int, input().split()))

le = [x for x in a if x % 2 != 0]
le.sort()

idx = 0
for i in range(len(a)):
    if a[i] % 2 != 0:
        a[i] = le[idx]
        idx += 1

print(*a)