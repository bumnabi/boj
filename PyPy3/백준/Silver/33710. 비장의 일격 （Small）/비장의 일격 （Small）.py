N,K=map(int,input().split())
s=input()
def dfs(s,depth):
  rtn=0
  if depth>K or not s:
    return 0
  
  for i in range(len(s)):
    if s[i]=='X': continue
    for j in range(i+1,len(s)):
      if s[i]==s[j]:
        deleted=(j-i)+1+dfs(s[j+1:],depth+1)
        rtn=max(rtn,deleted)
  
  return rtn

print( N-dfs(s,1) )