import sys
input=sys.stdin.readline

N=int(input())
arr = [sorted(map(int,input().split())) for _ in range(N)]

#색종이를 역순 정렬
arr.sort(reverse=True)

#dp[i] = i번째 색종이를 마지막으로 사용했을 때 쌓을 수 있는 최대 색종이 개수
dp=[1]*N
for i in range(N):
    w1,h1=arr[i]
    #i번째 색종이보다 작은 색종이를 찾아서 쌓을 수 있는지 확인(like LIS)
    for j in range(i):
        w2,h2=arr[j]
        if (w1<=w2 and h1<=h2):
            dp[i]=max(dp[i],dp[j]+1)

#최대값 출력
print(max(dp))