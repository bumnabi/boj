def isok(s):
    for i in range(1,len(s)//2 + 1):
        if s[-i*2:-i]==s[-i:]:
            return False 
    return True

def dfs(s):
    if len(s)==N:
        print(s)
        exit()

    for c in '123':
        if isok(s+c): dfs(s+c)

N=int(input())
dfs('')