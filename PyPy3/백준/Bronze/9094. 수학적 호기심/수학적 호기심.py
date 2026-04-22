def sol(n,m):
    ret=0
    # 0<a<b<n : 조건을 만족하는 2중 for문
    for a in range(1,n):
        for b in range(a+1,n):
            # 수식 계산
            result=(a*a + b*b + m) / (a*b)
            # 결과가 정수인지 판별 : 실수 연산 값에서 정수화 한값의 차이가 0이면 정수값
            if result-int(result)==0: ret+=1
    return ret

for i in range(int(input())):
    n,m=map(int,input().split())
    print( sol(n,m) )