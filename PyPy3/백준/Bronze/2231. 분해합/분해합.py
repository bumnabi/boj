#x의 분해합을 구한다
def sol(x):
    rtn=x
    for i in str(x):
        rtn+=int(i)
    return rtn

#1부터 N까지 모든 수에 대해서 검사
N=int(input())
for i in range(1, N):
    if sol(i)==N:
        print(i)
        break 
else:
    print(0)