from bisect import bisect_left as bl
for _ in range(int(input())):
    N,M=map(int,input().split())
    nl=list(map(int,input().split()))
    ml=list(map(int,input().split()))
    ml.sort()
    ans=0
    for i in nl:
        ans+=bl(ml,i)
    print(ans)