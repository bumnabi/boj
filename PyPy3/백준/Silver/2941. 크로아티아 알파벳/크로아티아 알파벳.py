alphabet=['c=','c-','d-','lj','nj','s=','z=']
s=input()
stack=[]
ans=0
for i in s:
  stack.append(i)
  is_pop=False
  if  ''.join(stack[-3:]) =='dz=':
    is_pop=True
    ans+=1
    for _ in range(3):
      stack.pop()
  elif ''.join(stack[-2:]) in alphabet:
    is_pop=True
    ans+=1
    for _ in range(2):
      stack.pop()
  if is_pop:
    ans += len(stack)
    while stack:
      stack.pop()

ans+=len(stack)
print(ans)