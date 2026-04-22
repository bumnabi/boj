import sys
input=sys.stdin.readline
N=int(input().strip())

stack=[]
for _ in range(N):
    s=input().strip()
    ans=0
    ans_v=[]
    for i,v in enumerate(s):
        if not stack: 
            stack.append('(')
            ans_v.append('(')
            if v=='U': ans+=1
            continue

        if v=='U' and stack[-1]=='(':
            ans+=1
            stack.pop()
            ans_v.append(')')
        elif v=='C':
            if len(s)-1 - i < len(stack):
                stack.pop()
                ans+=2
                ans_v.append(')')
            else:
                stack.append('(')
                ans_v.append('(')
    print(ans)
    print(*ans_v,sep='')