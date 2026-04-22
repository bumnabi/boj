#chekc() :
# 해당 깊이까지의 후보수(canidate number)가 조건을 만족하는지 검사
#예시 : N=4 , +++++0+-++
#sign tbl 
#    0 1 2 3
# 0: + + + +
# 1:   + 0 +
# 2:     - +
# 3:       +
# depth가
# 0 이면, y:0, x:0 검사
# 1 이면, y:0~1, x:0~1 검사
# 2 이면, y:0~2, x:0~2 검사
# 3 이면, y:0~3, x:0~3 검사 
# depth 0~3까지 모두 만족하면 bingo
def check(depth,can):
    for y in range(depth+1):
        p_sum=0
        for x in range(y,depth+1):
            p_sum+=can[x]
            if sign_tbl[y][x]=='+' and p_sum<=0:
                return False
            elif sign_tbl[y][x]=='-' and p_sum>=0:
                return False 
            elif sign_tbl[y][x]=='0' and p_sum!=0:
                return False 
    return True

#N길이가 될때까지 depth 깊이를 만족하는 적절한 수를 결정하고,재귀호출
def solve(depth,candidate):
    if len(candidate)==N:
        print(*candidate)
        return True
    
    for v in range(-10,11):
        #후보값 v가 조건을 만족하면 재귀호출
        if check(depth,candidate+[v]):
            if solve(depth+1,candidate+[v]): return True

    return False

#input & init
N=int(input())
s=list(input())

sign_tbl=[]
valid_nums=[]
idx=0
#fill the sign_table
for i in range(N,0,-1):
    row=[' ']*(N-i) + s[idx:idx+i]
    sign_tbl.append(row)
    idx+=i

solve(0,[])