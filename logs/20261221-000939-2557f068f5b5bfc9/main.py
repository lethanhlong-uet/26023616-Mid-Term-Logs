a = list(map(int, input().split()))
n = len(a)

if n > 0:
    dp = []
    truoc = []
    for i in range(n):
        dp.append(1)
        truoc.append(-1)

    for i in range(n):
        for j in range(i):
            if a[j] <= a[i] and dp[j] + 1 >= dp[i]:
                dp[i] = dp[j] + 1
                truoc[i] = j

    max_idx = 0
    for i in range(n):
        if dp[i] > dp[max_idx]:
            max_idx = i

    res = []
    cur = max_idx
    while cur != -1:
        res.append(a[cur])
        cur = truoc[cur]
    res.reverse()

    for x in res:
        print(x, end=" ")