import sys
input=sys.stdin.readline
print=lambda x:sys.stdout.write(str(x)+'\n')
n=int(input())
stack=[]
for _ in range(n):
  l=list(map(int,input().split()))
  a=l[0]
  if a==1:
    stack.append(l[1])
  elif a==2:
    print(stack.pop() if stack else -1)
  elif a==3:
    print(len(stack))
  elif a==4:
    print(int(not stack))
  elif a==5:
    print(stack[-1] if stack else -1)