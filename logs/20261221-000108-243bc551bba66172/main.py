a = list(map(int, input().split()))
k = int(input())

tong = 0
for x in a:
    if len(str(x)) == k:
        tong += x

print(tong)