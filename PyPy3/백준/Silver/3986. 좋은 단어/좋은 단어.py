n=int(input())
ans=0
for i in range(1,n+1):
    stack=[]
    for j in input():
        if stack and stack[-1]==j:
            stack.pop()
        else:
            stack.append(j)

    if not stack: ans+=1
print(ans)