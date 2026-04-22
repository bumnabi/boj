n=int(input())
l=list(map(int,input().split()))
l.sort(reverse=True)
ans=0
#각 묘목이 다 자라는 날을 구하고, 가장 늦게 자라는 묘목이 ans
for i in range(n):
    ans=max(i+1+l[i],ans)

#이장님이 방문하는 날은 묘목이 다 자란 다음날이다
print(ans+1)