from collections import Counter,deque
n=int(input())
arr=list(map(int,input().split()))
cnt=Counter(arr)

answer=[-1]*n
stack=deque()

for i in range(n):
    while stack and stack[-1][0]<cnt[arr[i]]:
        tmp,idx=stack.pop()
        answer[idx]=arr[i]
    stack.append((cnt[arr[i]],i))

print(*answer)