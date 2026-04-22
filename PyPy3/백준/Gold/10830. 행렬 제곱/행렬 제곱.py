import math 

def matrix_mul(A,B,C):
    temp=[[0]*N for _ in range(N)]

    for y in range(N):
        for x in range(N):
            s=0
            for j in range(N):
                s+=A[y][j]*B[j][x]
            temp[y][x]=s%1000

    for y in range(N):
        for x in range(N):
            C[y][x] = temp[y][x]

def base_matrix_gen(cnt,src,dst):
    for i in range(2,cnt+1):
        matrix_mul(dst[i-1],dst[i-1],dst[i])

def matrix_add(src,dst):
    for y in range(N):
        for x in range(N):
            dst[y][x]+=src[y][x]%1000

def log(y):
    rtn=[]
    while y>0:
        x=int(math.log2(y))
        rtn.append(x)
        y=y-2**x

    return rtn

N,B=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(N)]
#2의 제곱의 합 형식으로 변환 10  ==> [3,0] ==> 2**3 + 2**0 
#굉장히 큰수도 2제곱의 합으로 변환하면 몇번 계산하지 않아도 된다.
log_l=log(B)

#2**0 ~ 2**(x) 까지의 값을 저장
base_matrix=[ [[0]*N for _ in range(N)] for _ in range(max(log_l)+1)]

ans=[[0]*N for _ in range(N)]
#base_matrix[0] 값은 원본데이타 
matrix_add(arr,base_matrix[0])
if B>1:
    #base_matrix[1] 은 원본*원본 2**1 
    matrix_mul(arr,arr,base_matrix[1])
    #나머지 값들을 생성
    base_matrix_gen(max(log_l),base_matrix[1],base_matrix)

#ans 계산 : 우선 첫번째 값을 추가
matrix_add(base_matrix[log_l[0]],ans)
#나머지 값들을 곱한다
for i in log_l[1:]:
    matrix_mul(base_matrix[i],ans,ans)
#결과 출력
for row in ans:
    print(*row)
