import sys
input=sys.stdin.readline
print=sys.stdout.write


N=int(input())
arr=list(map(int,input().split()))

stack=[]

for i,v in enumerate(arr):
    if stack and stack[-1][1]>v:
        print(str(stack[-1][0])+' ')
        stack.append((i+1,v))
    elif stack and stack[-1][1]<v:
        while stack and stack[-1][1]<v:
            stack.pop()
        if stack:
            print(str(stack[-1][0])+' ')
        else:
            print('0 ')
        stack.append((i+1,v))        
    else:
        stack.append((i+1,v))
        print('0 ')