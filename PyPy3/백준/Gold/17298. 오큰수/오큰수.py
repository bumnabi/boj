from collections import deque

#init & input()
n = int(input())
arr = list(map(int, input().split()))
stack=deque()
#0. 정답을 저장을 리스트 선언
answer=[-1]*n

for i in range(n):
    #2.현재 arr[i] 값이 stack값 보다 크면 stack 값을 pop하고, 
    #현재 arr[i] 값을 stack값의 answer[idx]에 저장한다.
    while stack and stack[-1][0] < arr[i]:
        tmp, idx = stack.pop()
        answer[idx]=arr[i]

    #1. 개별 데이타를 stack에 추가한다.     
    stack.append((arr[i],i))

print(*answer)