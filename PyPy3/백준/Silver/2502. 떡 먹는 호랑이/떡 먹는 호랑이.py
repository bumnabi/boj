
def calc():
    a_cnt,b_cnt=dp[D].count('A'),dp[D].count('B')

    for A in range(1,K+1):
        for B in range(1,K+1):
            #print(A,B,a_cnt,b_cnt,(K-a_cnt*A)//b_cnt,(K-a_cnt*A)%b_cnt )
            if B==(K-a_cnt*A)//b_cnt and (K-a_cnt*A)%b_cnt==0:
                print(A)
                print(B)
                return
    print('error')

if __name__=='__main__':
    D,K=map(int,input().split())

    dp=['']*(D+1)
    dp[1]='A'
    dp[2]='B'

    for i in range(3,D+1):
        dp[i]=dp[i-1]+dp[i-2]

    calc()