# 문제를 잘 이해해야 한다!
# arr요소를 몇번을 사용하던 N보다 작으면 된다. 
# N의 자리수 만큼의 조합을 만들어보면 된다. 
# N 789 라면 3자리 숫자의 조합까지 해보면 된다
# 중복순열을 만드는 product를 사용하면 쉽게 중복순열을 만들 수 있다.
from itertools import product
N,K=map(int,input().split())
arr=input().split()

ans=0
#1자리부터 N의 자리수만큼의 중복순열을 만든다.
for j in range(1,len(str(N))+1):
    for i in product(arr,repeat=j):
        s=int("".join(i))
        if s<=N and ans<s:ans=s

print(ans)