def count(s,jinsu):
    n=len(s)
    sub_s=[[0]*n for _ in range(n)]
    dp=[[0]*n for _ in range(n)]

    if len(s) >= 2 and s[0]=='0':
        return 0
    
    for y in range(n):
        for x in range(y,n):
            sub_s[y][x]=s[y:x+1]

    for x in range(n):
        cnt=0
        for y in range(x+1):
            if len(sub_s[y][x]) >= 2 and sub_s[y][x][0] == '0': 
                dp[y][x]=cnt
                continue
            if sub_s[y][0]=='0' and len(sub_s[y][x]) <= x: 
                dp[y][x]=cnt
                continue
            if int(sub_s[y][x]) < jinsu :
                s_l=len(sub_s[y][x])
                if y-1<0 or x-s_l <0: 
                    cnt+=1
                else:
                    cnt += dp[y-1][x-s_l]
            dp[y][x]=cnt

    return dp[-1][-1]

def sol(s):
    answer=0
    for i in range(1,len(s)):
        jinsu=s[-i:]
        if jinsu[0]=='0': continue
        answer+=count(s[:-i], int(jinsu) )
    return answer

print( sol(input()) )