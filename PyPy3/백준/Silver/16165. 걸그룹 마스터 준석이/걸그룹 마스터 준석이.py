N,M=map(int,input().split())
d_t={}
d_m={}
for _ in range(N):
    team=input()
    d_t[team]=[]
    for i in range(int(input())):
        member=input()
        d_t[team].append(member)
        d_m[member]=team
    d_t[team].sort()

for _ in range(M):
    q=input()
    mode=int(input())
    if mode:
        print(d_m[q])
    else:
        for v in d_t[q]:
            print(v)