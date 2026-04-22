N,M,T=map(int,input().split())

l=[list(map(int,input().split())) for _ in range(N)]
T=[list(map(int,input().split())) for _ in range(T)]

DEBUG=False
idxs=[ [i,i+1] for i in range(N-1)]
idxs2=[ [i,i+1] for i in range(M-1)] + [[0,M-1]]

for i,d,cnt in T:
    #회전
    cnt=cnt%M
    for j in range(i-1,N,i):
        if d==0:
            l[j]=l[j][-cnt:] + l[j][:-cnt]
        else:
            l[j]=l[j][cnt:]+l[j][:cnt]
    if DEBUG:print('rotate :',l)

    #remove : candiate에 담아 두었다가 한꺼번에 0으로
    candidate=[]
    #다른 원판 같은 위치 비교
    for j in range(M):
        for a,b in idxs:
            if l[a][j]!=0  and l[a][j]==l[b][j]:
                candidate.append((a,j))
                candidate.append((b,j))

    #같은 원판의 좌우 비교
    for j in range(N):
        for a,b in idxs2:
            if l[j][a]!=0 and l[j][a]==l[j][b]:
                # l[j][a],l[j][b]=0,0
                candidate.append((j,a))
                candidate.append((j,b))

    for j,k in candidate:
        l[j][k]=0
    if DEBUG:print('remove : ',l)

    #삭제된게 없을 때 평균구하고 변경
    if not candidate:
        if DEBUG: print('not removed')
        sum_remain=0
        cnt=0
        for j in range(N):
            for k in range(M):
                if l[j][k]:
                    sum_remain+=l[j][k]
                    cnt+=1

        avg= sum_remain/cnt if cnt>0 else 0
        if DEBUG:print('avg',avg)
        for j in range(N):
            for k in range(M):
                if l[j][k]!=0 and l[j][k] < avg:
                    l[j][k]+=1
                elif l[j][k]!=0 and l[j][k] > avg:
                    l[j][k]-=1
        if DEBUG:print('avg :',l)

ans=0
for j in range(N):
    ans+=sum(l[j])
print(ans)