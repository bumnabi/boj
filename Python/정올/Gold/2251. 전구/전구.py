import sys
input=sys.stdin.readline

#입력
N=int(input())
s1=list(map(int,input().split()))
s2=list(map(int,input().split()))

# 문제의 예시를 바탕으로 한 상태 값
# 0,4,2
# 1,0,4
# 2,2,1
# 3,1,5
# 4,3,3
# 상태 값 구성 (스위치idx,전구idx,스위치번호)
arr=[[] for i in range(N)] 
for i in range(N):
    arr[i].append(i)
    arr[i].append(s2.index(s1[i]))
    arr[i].append(s1[i])

record=[[] for _ in range(N)]
dp=[1]*N

for i in range(N):
    #record에 저장되는 3개 값
    # 1. 현재까지의 최대 길이
    # 2. 이전 인덱스
    # 3. 출력할 스위치의 번호
    record[i]=[1,i,arr[i][2]]
    # record[i]=i
    for j in range(i):
        # 교차되지 않는 전선일 때
        if arr[j][0]<arr[i][0] and arr[j][1]<arr[i][1]:
            # dp 갱신이 가능 한 경우에(현재보다 더 연결선이 많은 경우)
            if dp[j]+1>dp[i]:
                dp[i]=dp[j]+1
                record[i]=[dp[i],j,arr[i][2]]

#역 추적 : 최대 길이를 가진 인덱스부터 시작해서 이전 인덱스를 따라가며 스위치 번호를 기록
m=max(dp)
idx=dp.index(m)
ans=[]
while True:
    ans.append(record[idx][2])
    if record[idx][0]==1: #최대 길이가 1이면 더 이상 이전 인덱스가 없으므로 반복문 종료
        break
    idx=record[idx][1]

#정렬 후 출력
ans.sort()
print(m)
print(*ans)