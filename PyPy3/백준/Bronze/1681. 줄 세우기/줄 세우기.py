N,L=input().split()
N=int(N)
ans=1
n=0
while True:
    if L not in str(ans):
        n+=1
        if n==N: break
    ans+=1
print(ans)