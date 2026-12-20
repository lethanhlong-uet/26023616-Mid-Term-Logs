a = list(map(int, input().split()))
k = int(input())

# Lấy ra các số có đúng k chữ số (dùng abs để tránh tính cả dấu '-')
k_nums = [x for x in a if len(str(abs(x))) == k]
k_nums.sort()

idx = 0
for i in range(len(a)):
    if len(str(abs(a[i]))) == k:
        a[i] = k_nums[idx]
        idx += 1

print(*a)