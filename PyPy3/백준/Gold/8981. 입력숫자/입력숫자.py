N=int(input())
l=list(map(int,input().split()))

ans=[0]*N
ans[0]=l[0]
prev_pos=0
for i in range(N-1):
    np=l[i]+prev_pos
    while ans[np%N]!=0:
        np+=1
    np%=N
    ans[np]=l[i+1]
    prev_pos=np
print(N)
print(*ans)