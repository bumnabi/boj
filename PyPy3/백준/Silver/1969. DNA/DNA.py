N,M=map(int,input().split())

arr=[input() for _ in range(N)]

DNA='ACGT'
ans_dna=''
ans_dist=0

for x in range(M):
    min1=9999
    m_c=''
    for c in DNA:
        cnt=0
        for y in range(N):
            if c!=arr[y][x]: cnt+=1 
        if min1 > cnt:
            min1=cnt
            m_c=c
    ans_dna+=m_c
    ans_dist+=min1

print(ans_dna)
print(ans_dist)