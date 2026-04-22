import math 

n,s=map(int,input().split())
arr=list(map(int,input().split()))

#arr에 s만큼 일괄 빼기하고 절대값을 구한다.
temp=[abs(i-s) for i in arr]
#gcd를 구한다. 
print(math.gcd(*temp))

#temp=[1,2,3,4] 라면 
# gcd(*temp) 는 gcd(1,2,3,4) 와 같다 
# *는 unpacking 연산자라고 한다.