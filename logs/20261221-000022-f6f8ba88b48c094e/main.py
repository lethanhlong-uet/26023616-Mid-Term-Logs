a = list(map(int, input().split()))
b = list(map(int, input().split()))
tang_dan = True
if len(a) >= 2 and a[0] > a[-1]:
    tang_dan = False
elif len(b) >= 2 and b[0] > b[-1]:
    tang_dan = False

res = a + b

if tang_dan == True:
    res.sort()
else:
    res.sort(reverse=True)

for x in res:
    print(x, end=" ")