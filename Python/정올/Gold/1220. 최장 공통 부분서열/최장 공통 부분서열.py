A=input()
B=input()
AL,BL=len(A),len(B)

dp=[[0]*(BL+1) for _ in range(AL+1)]

for i in range(1,AL+1):
    for j in range(1,BL+1):
        if A[i-1]==B[j-1]:
            dp[i][j]=dp[i-1][j-1]+1
        else:
            dp[i][j]=max(dp[i-1][j],dp[i][j-1])

print(dp[-1][-1])