N=int(input())
arr=[list(map(int,input().split())) + [i+1] for i in range(N)]

#area, height, weight : 역순으로 정렬 , 면적이 큰게 먼저 오도록
arr.sort(reverse=True)

#변수 선언 
dp_h=[0]*N    #dp_h[i] : i번째까지의 최대 높이
dp_cnt=[1]*N  #dp_cnt[i] : i번째까지의 최대 개수

#record[i] : i번째까지의 최대 개수와 그때의 인덱스를 저장
record=[[1,i] for i in range(N)]

#lis 알고리즘을 이용하여 최대 개수 구하기
# dp[i] : i번째까지의 최대 개수
for i in range(N):
    a1,h1,w1,_=arr[i]
    dp_h[i]=h1
    
    for j in range(i):
        a2,h2,w2,_=arr[j]

        #조건 : i가 j보다 면적, 무게 모두 작으면 j위에 i를 올릴 수 있음
        #기존 dp[i]보다 dp[j] + 1이 더 크면 갱신 
        #그때 record[i]에는 i번째까지의 최대 개수와 인덱스 j를 저장(역추적 위해서)
        if a2>=a1 and w2>=w1 and dp_h[j]+h1>dp_h[i]:
            dp_h[i]=dp_h[j]+h1
            dp_cnt[i]=dp_cnt[j]+1
            record[i]=[record[j][0]+1,j]

#결과 출력
#역추적 인덱스 구하기
idx=dp_h.index(max(dp_h))
print(dp_cnt[idx])
while True:
    print(arr[idx][3])
    if record[idx][0]==1:
        break
    idx=record[idx][1]