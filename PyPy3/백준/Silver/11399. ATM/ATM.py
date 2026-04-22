n=int(input())
m=list(map(int,input().split()))

m.sort()
ans=0  #누적 시간
time=0 #각 개인별 대기시간
for i in range(n):
    time += m[i]
    ans += time 
print(ans)