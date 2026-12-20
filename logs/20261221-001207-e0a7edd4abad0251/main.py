a = list(map(int, input().split()))

if len(a) > 0:
    best = [a[0]]
    curr = [a[0]]

    for i in range(1, len(a)):
        if a[i] >= a[i - 1]:
            curr.append(a[i])
        else:
            curr = [a[i]]

        if len(curr) > len(best):
            best = curr[:]

    for x in best:
        print(x, end=" ")