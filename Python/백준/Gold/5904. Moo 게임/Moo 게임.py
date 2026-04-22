#moo(n)의 길이 정보를 생성하고 저장
cnt=[0]*28
cnt[0]=3
def gen_cnt(n):
    if cnt[n]!=0: return cnt[n]
    v=gen_cnt(n-1) + (n+3) + gen_cnt(n-1)
    cnt[n]=v
    return v

#dfs탐색으로 n에 해당하는 글자를 return
def moo(n):
    #3보다 작으면
    if n<=3: return 'moo'[n-1]
    #cnt 리스트를 순회하며, 앞부분 + 가운데 + 뒷부분 : 가운데, 뒷부분 위치 값을 return
    #앞부분은 이미 재귀호출이 되었기 때문에 검사할 필요가 없음
    for i in range(1,28):
        # n이 cnt[i] 보다 작으면, 가운데 인지, 뒷부분인지 구분한다
        if n <= cnt[i]:
            mid=cnt[i-1]+ i+3
            #가운데 부분일때 값 return : 첫글자만 m 나머지는 o
            if n <= mid:
                return 'm' if cnt[i-1]+1==n else 'o'
            #뒷부분일때 offet계산하고 재귀호출 
            return moo(n-mid)

gen_cnt(27)
print(moo(int(input())))