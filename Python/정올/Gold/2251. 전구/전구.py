import sys
input=sys.stdin.readline

#입력
N=int(input())
s1=list(map(int,input().split()))
s2=list(map(int,input().split()))

#전구번호 -> 전구 위치
pos=[0]*(N+1)
for i in range(N):
    pos[s2[i]]=i

#각 스위치에 연결된 전구 위치만 1차원 리스트로 저장
b = [pos[num] for num in s1]

parent=[-1]*N
dp=[1]*N
for i in range(N):
    parent[i]=-1
    for j in range(i):
        # 교차되지 않는 전선일 때
        if  b[j]<b[i] and dp[i]<dp[j]+1:
            # dp 갱신이 가능 한 경우에(현재보다 더 연결선이 많은 경우)
            dp[i]=dp[j]+1
            parent[i]=j

#역 추적 : 최대 길이를 가진 인덱스부터 시작해서 이전 인덱스를 따라가며 스위치 번호를 기록
m=max(dp)
idx=dp.index(m)
#idx = dp.index(max(dp)) 즉, 최대값을 얻을 수 있는 스위치의 인덱스 값
ans=[]
while idx!=-1:
    ans.append(s1[idx])
    idx=parent[idx]

#정렬 후 출력
ans.sort()
print(m)
print(*ans)