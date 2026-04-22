import sys
input=sys.stdin.readline
for _ in range(int(input())):
    N=int(input())
    s1=[tuple(map(int,input().split())) for _ in range(N)]
    s1.sort()

    ans=1
    high_rank=s1[0][1]
    for v in s1:
        if high_rank>v[1]: #랭킹이기 때문에 숫자가 낫으면 랭킹이 더 높다
          high_rank=v[1]
          ans+=1

    print(ans)