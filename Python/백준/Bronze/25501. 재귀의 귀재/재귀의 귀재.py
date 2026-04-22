def recursion(s,l,r,cnt):
  if l>=r: return (1,cnt)
  if s[l]!=s[r]: return (0,cnt)
  return recursion(s,l+1,r-1,cnt+1)

def isPalindome(s):
  return recursion(s,0,len(s)-1,1)

for _ in range(int(input())):
  print(*isPalindome(input()))