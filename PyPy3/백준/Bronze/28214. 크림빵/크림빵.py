# 입력
n,k,p = map(int, input().split())
l = list(map(int, input().split()))

answer = 0
# n개의 묶음을 검사한다.
for n1 in range(n):
    # 각 묶음을 Slicing 한다.
    l2 = l[n1*k:n1*k+k]
    
    # 각 묶음에서 0의 갯수를 카운트 한다. 
    if l2.count(0) < p:
        answer += 1

print(answer)
