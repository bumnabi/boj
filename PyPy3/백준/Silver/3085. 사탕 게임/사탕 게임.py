arr=[]

def diffvalue(dir,i,idx):
    if dir=='r':
        return arr[idx][i]==arr[idx][i+1]
    else:
        return arr[i][idx]==arr[i+1][idx]

def count(dir,idx):
    cnt=1 
    rtn=0
    for i in range(0,N-1):
        if diffvalue(dir,i,idx):
            cnt+=1 
        else: 
            rtn=max(rtn,cnt)
            cnt=1
    rtn=max(rtn,cnt)
    return rtn

N=int(input())
for r in range(N):
    arr.append(list(input()))

ans=[1]
for r in range(N):
    ans.append(count('r',r))
    ans.append(count('c',r))
    for c in range(N):
        if c!=N-1:
            arr[r][c],arr[r][c+1]=arr[r][c+1],arr[r][c]
            ans.append(count('c',c))
            ans.append(count('c',c+1))
            ans.append(count('r',r))
            arr[r][c],arr[r][c+1]=arr[r][c+1],arr[r][c]
        if r!=N-1:
            arr[r][c],arr[r+1][c]=arr[r+1][c],arr[r][c]        
            ans.append(count('r',r))
            ans.append(count('r',r+1))
            ans.append(count('c',r))
            arr[r][c],arr[r+1][c]=arr[r+1][c],arr[r][c]
print(max(ans))