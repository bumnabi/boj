N,S,R=map(int,input().split())
broken=list(map(int,input().split()))
spair=list(map(int,input().split()))

l=['']*(N+1)

for i in spair: l[i]='S'

for i in broken:
    if l[i]=='S':
        l[i]=''
    else:
        l[i]='B'

ans=0
for i in range(1,N+1):
    if l[i]=='B': #Broken case
        if i>1 and l[i-1]=='S':
            l[i-1]=l[i]='' 
            continue
        if i<N and l[i+1]=='S': 
            l[i+1]=l[i]=''
            continue

        ans+=1
print(ans)