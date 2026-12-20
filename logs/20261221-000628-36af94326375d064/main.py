s = list(input().strip())
n = len(s)
res = int("".join(s))

for i in range(n):
    for j in range(i + 1, n):
        tam = s[i]
        s[i] = s[j]
        s[j] = tam

        val = int("".join(s))
        if val < res:
            res = val
        tam = s[i]
        s[i] = s[j]
        s[j] = tam

print(res)