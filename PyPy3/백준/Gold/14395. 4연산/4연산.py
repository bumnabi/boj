from collections import deque
s,t=map(int,input().split())

v={}
ans='-1'
def bfs(n):
    q=deque()
    q.append((n,''))
    v[n]=True 

    while q:
        n,path=q.popleft()
        if n==t:
            global ans
            ans=path if path else '0'
            return

        for op in '*+-/':
            if op=='*':
                nn=n*n
            elif op=='+':
                nn=n+n
            elif op=='-':
                nn=n+n
            elif op=='/':
                nn=n/n
            n_path=path+op
            if nn and nn not in v and nn < 2*t:
                v[nn]=1
                q.append((nn,n_path))

bfs(s)
print(ans)