def sol(idx,s):
  l=[]
  ans=0
  for i in range(len(s)):
    l.append(s[i])
    if "".join(l[-2:])=='{}':
      l.pop()
      l.pop()

  while l:
    a=l.pop()
    if a=='{': ans+=1
    a=l.pop()
    if a=='}': ans+=1

  print(f'{idx}. {ans}')

idx=1
while True:
  s=input()
  if s[0]=='-': break
  sol(idx,s)
  idx+=1