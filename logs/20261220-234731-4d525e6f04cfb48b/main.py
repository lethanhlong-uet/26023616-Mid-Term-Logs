arr = eval(input())

candidate = arr[0]
count = 1

for x in arr[1:]:
    if count == 0:
        candidate = x
        count = 1
    elif x == candidate:
        count += 1
    else:
        count -= 1

if arr.count(candidate) > len(arr) // 2:
    print(candidate)
else:
    print("not found")