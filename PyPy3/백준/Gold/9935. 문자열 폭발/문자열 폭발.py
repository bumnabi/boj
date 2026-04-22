S=input()
T=list(input())

stack=[]
l=len(T)
for i in S:
    stack.append(i)
    if stack and stack[-1]==i and stack[-l:] == T:
        for _ in range(l): stack.pop()

if stack:
    print(''.join(stack))
else:
    print('FRULA')