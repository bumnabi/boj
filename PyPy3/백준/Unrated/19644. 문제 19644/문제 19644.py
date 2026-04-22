import sys
input=sys.stdin.readline

L=int(input())
Ml,Mk_Pwr=map(int,input().split())
C=int(input())
Z=[int(input()) for _ in range(L)]
V=[0]*L

mk_cnt=0
for i,v in enumerate(Z):
    if (mk_cnt+1)*Mk_Pwr >= v:
        mk_cnt+=1
    else:
        if C > 0:
            C-=1
            V[i]=1
        else:
            print('NO')
            break

    if i-Ml+1 >= 0 and V[i-Ml+1]==0:
        mk_cnt-=1
else:
    print('YES')