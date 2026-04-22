s=input()
ans=[]
for i in s.split('.'):
    if i:
        a=len(i)//4
        b=len(i)%4

        t='AAAA'*a

        if b==2:
            t+='BB'
        elif b!=0:
            print(-1)
            break
        ans.append(t)
else:
    prev=''
    for i in s:
        if i=='X' and i!=prev:
            print(ans.pop(0),end='')
        elif i=='.':
            print(i,end='')
        prev=i