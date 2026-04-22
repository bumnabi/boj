N=int(input())
num=[int(input()) for _ in range(N)]
num.sort(reverse=True)

ans=num[0]
for i in range(1,N):
    ans=max(ans,num[i]*(i+1))

print(ans)