s = list(input().strip())
n = len(s)
res = ""

for i in range(n):
    for j in range(i + 1, n):
        tam = s[i]
        s[i] = s[j]
        s[j] = tam
        if s[0] != '0' or n == 1:
            val = "".join(s)
            if res == "" or val < res:
                res = val
        tam = s[i]
        s[i] = s[j]
        s[j] = tam

if res != "":
    print(res)
else:
    print("".join(s))