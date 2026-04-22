N,L = map(int,input().split())
pos=list(map(int,input().split()))
pos.sort()

end=-1
ans=0
for i,v in enumerate(pos):
    if end < v:
        end=v+L-1
        ans+=1

print(ans)