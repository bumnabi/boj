#1697 숨바꼭질, 실버1
from collections import deque

#입력 및 변수 초기화
n,k=map(int,input().split())

que=deque()
que.append(n)
max=100000
arr=[-1]*(max+1)
arr[n]=0
while que:
    i=que.popleft()
    if i == k:
        break 

    for j in [i-1,i+1,i*2]:
        if 0<= j <=max and arr[j]==-1:
            que.append(j)
            arr[j]=arr[i]+1

print(arr[k])