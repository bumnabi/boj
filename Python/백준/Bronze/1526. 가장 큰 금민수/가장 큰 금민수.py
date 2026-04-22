def dfs(n, t):
    global ans
    if n==len(s):
        if int(t)<=int(s):
            ans=max(int(t),ans)
        return

    for i in "47":
        dfs(n+1,t+i)

s=input()
ans=0 if len(s)==1 else int('7'*(len(s)-1)) 
dfs(0,'')
print(ans)