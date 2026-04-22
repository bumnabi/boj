from collections import deque

def bfs(a,b,c):
    Q=deque()
    Q.append([a,b,c])

    while Q:
        s =list(Q.popleft())
        s.sort()
        a,b,c=s

        if a==b==c: return 1
        if a<=0 or (a,b,c) in dic: continue
        dic[(a,b,c)]=1

        Q.append((a+a,b-a,c))
        Q.append((a,b+b,c-b))
        Q.append((a+a,b,c-a))
    return 0

a,b,c=map(int,input().split())
dic={}
print(bfs(a,b,c))