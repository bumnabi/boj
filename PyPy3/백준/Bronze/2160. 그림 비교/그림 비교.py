#i,j 테이블의 다른 갯수 리턴
def diff_table(i,j):
    rtn=0
    for y in range(5):
        for x in range(7):
            if arr[i][y][x] != arr[j][y][x]: rtn+=1
    return rtn

N=int(input())
arr=[[] for _ in range(N)]
for  i  in range(N):
    for _ in range(5):
        arr[i].append(input())

min_cnt=100
ans=(-1,-1)
#for문으로 비교 조합 생성 (i,j)
for i in range(N):
    for j in range(i+1,N):
        #i,j table을 비교
        diff_cnt=diff_table(i,j)
        if  min_cnt > diff_cnt:
            min_cnt = diff_cnt
            ans = (i+1,j+1)

print(*ans)