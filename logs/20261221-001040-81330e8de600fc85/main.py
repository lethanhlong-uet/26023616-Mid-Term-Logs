s = input().strip()
stack = []
ok = True

for ch in s:
    if ch == '(' or ch == '[' or ch == '{':
        stack.append(ch)
    elif ch == ')' or ch == ']' or ch == '}':
        if len(stack) == 0:
            ok = False
            break
        dau = stack.pop()
        if ch == ')' and dau != '(':
            ok = False
            break
        if ch == ']' and dau != '[':
            ok = False
            break
        if ch == '}' and dau != '{':
            ok = False
            break

if ok == True and len(stack) == 0:
    print("YES")
else:
    print("NO")