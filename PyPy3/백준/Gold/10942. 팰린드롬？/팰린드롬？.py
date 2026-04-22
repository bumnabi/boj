import sys
input=sys.stdin.readline
print=sys.stdout.write

#주어진 리스트가 palindrome인지 판단
def is_palindrome(s,left,right):
    while left<right:
        if s[left]!=s[right]:
            return 0
        left+=1
        right-=1
    return 1 

#입력
N=int(input())
arr=list(map(int,input().split()))
dp=[[0]*N for _ in range(N)]

#dp를 채운다
for i in range(N):
    for j in range(i,N):
        # 이미 검사하였으면 continue 
        if dp[i][j]: continue
        # i,j 구간을 검사한다
        dp[i][j]=is_palindrome(arr,i,j)
        # 팰린드롬이면 update 가능한 dp구간에 업데이트 한다.
        # 예를 들어 3 ~ 10이 팰린드롬이면, 4~9,5~8,6~7도 팰린드롬이다.
        if dp[i][j]: 
            left,right=i,j
            while left <= right:
                dp[left][right]=1
                left+=1
                right-=1

#입력받고 결과 출력
for _ in range(int(input())):
    a,b=map(int,input().split())
    print( str(dp[a-1][b-1])+'\n' )