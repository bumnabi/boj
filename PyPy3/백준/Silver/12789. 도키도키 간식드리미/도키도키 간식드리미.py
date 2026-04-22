N=int(input())
l=list(map(int,input().split()))

cur=1
stack=[]

for i in l:
    if i==cur: 
        cur+=1 
    else:
        stack.append(i)

    while stack and stack[-1]==cur:
        stack.pop()
        cur+=1

print('Sad' if stack else 'Nice' )