#input
N=int(input())
A=list(map(int,input().split()))
B=list(map(int,input().split()))

#문제에서 B는 재배치하지 않고, A를 배치한다고 했으나
#곱셈합의 최소값만 구하면 되기 때문에 의미없는 문구이다. 
#A는 오름차순, B는 내림차순으로 정렬하고 서로 곱하고 더하면 최소값이 된다.
A.sort()
B.sort(reverse=True)

ans=0
for a,b in zip(A,B):
    ans+=a*b 

print(ans)