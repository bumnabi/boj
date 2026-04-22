N=int(input())
l=[int(input()) for _ in range(N)]

ans=0
v=l[-1]
for i in range(N-2,-1,-1):
    if l[i] >= v:
        ans += l[i]-(v-1)
        v=v-1
    else:
        v=l[i]
print(ans)