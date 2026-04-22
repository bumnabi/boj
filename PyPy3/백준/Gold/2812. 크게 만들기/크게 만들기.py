from collections import deque

N,K=map(int,input().split())
num=input()

stack=deque()
cnt=0
for i in num:
    while stack and stack[-1] <i and cnt < K:
        stack.pop()
        cnt+=1
    stack.append(i)

while len(stack)!=N-K:
    stack.pop()

print(''.join(stack))