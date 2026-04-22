S=list(input())
T=list(input())

ans=0
def dfs(t):
    if len(S)==len(t):
        global ans
        if S==t: ans=1
        return

    if t[0]=='B':
        dfs(t[1:][::-1])
    
    if t[-1]=='A':
        dfs(t[:-1])


dfs(T)
print(ans)