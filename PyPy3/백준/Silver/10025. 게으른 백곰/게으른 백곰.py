N,K=map(int,input().split())
MAX=1000001
X=[0]*MAX
max_i=0
for _ in range(N):
    g,i=map(int,input().split())
    X[i]=g
    max_i=max(max_i,i)
win=sum(X[:2*K+1])
ans=win

for i in range(K+1,max_i+1-K):
    win=win+X[i+K]-X[i-K-1]
    ans=max(ans,win)

print(ans)