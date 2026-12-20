a = list(map(int, input().split()))

chan_idx = []
for i in range(0, len(a), 2):
    chan_idx.append(a[i])

chan_idx.sort()

idx = 0
for i in range(0, len(a), 2):
    a[i] = chan_idx[idx]
    idx += 1

for x in a:
    print(x, end=" ")