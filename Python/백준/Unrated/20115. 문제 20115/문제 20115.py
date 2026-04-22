n=int(input())
l=list(map(int,input().split()))

# 알고리즘:용량이 큰 음료에다 용량이 적은 음료 절반식 누적
l.sort()
#초기값은 가장 큰 용량
ans=l[-1]
#나머지 음료는 절반식 누적
for i in l[:-1]:
    ans+=i/2

print(ans)