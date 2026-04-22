def sum(a):
  rtn=0
  for i in a:
    rtn+=int(i)
  return rtn

s=input()
l=len(s)//2
print('LUCKY' if sum(s[:l])==sum(s[l:]) else 'READY')