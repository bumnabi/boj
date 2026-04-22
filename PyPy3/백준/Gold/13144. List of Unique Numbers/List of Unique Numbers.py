#입력
N=int(input())
l=list(map(int,input().split()))
L=R=ans=0
V={}
while L<N:
    #중복된 값이 나올때까지 R 증가
    while R<N and V.get(l[R],0)==0:
        V[l[R]]=1
        R+=1

    #정답갯수 누적 (R-L 개수 만큼 조합이 생김)
    ans+=R-L

    # l[L] 차감 및 L 증가
    V[l[L]]-=1
    if V[l[L]]==0:
        del V[l[L]]
    L+=1

print(ans)