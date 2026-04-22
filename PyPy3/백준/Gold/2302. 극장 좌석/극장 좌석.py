#전체적인 알고리즘

#1. 연속된 숫자에 따른 경우의수를 점화식으로 계산한다. 
#2. fixed(고정된수)를 기준으로 연속된 숫자의 갯수를 구한다. 
#3. 구한수를 계속 answer에 곱한다. 
#4. 마지막 fixed수부터 전체 길이까지를 또 계산하고 answer에 곱한다.

#1. 연속된 숫자에 따른 경우의수를 점화식으로 계산한다. 
case=[1,1,2]
for _ in range(3,41):
    case.append( case[-2]+case[-1] )

#입력
N=int(input())
M=int(input())

fixed=[]
for _ in range(M):
    fixed.append(int(input()))
#고정위치 정렬
fixed.sort()

answer=1
prev=0
#2. fixed(고정된수)를 기준으로 연속된 숫자의 갯수를 구한다. 
#3. 구한수를 계속 answer에 곱한다. 
for cur in fixed:
    answer*=case[cur-prev-1]
    prev=cur
#4. 마지막 fixed수부터 전체 길이까지를 또 계산하고 answer에 곱한다.
answer*=case[N-prev]

print(answer)

#아래는 점화식 도출을 위한 dfs탐색 : 그냥 봐서는 점화식을 만들수가 없었다. 
# answer=0
# def dfs(N,pos,lst,is_swap,fixed):
#     global answer
#     if pos==N-1:
#         answer+=1
#         #print(answer,lst)
#         return 
    
#     if fixed[pos] or fixed[pos+1] or is_swap:
#         dfs(N,pos+1,lst,False,fixed)
#     else:
#         lst2=lst.copy()
#         lst2[pos],lst2[pos+1]=lst2[pos+1],lst2[pos]
#         dfs(N,pos+1, lst,False,fixed)
#         dfs(N,pos+1, lst2,True,fixed)

# def sol():
#     global answer
#     for N in range(1,41):
#         M=0
#         answer=0
#         arr=[i for i in range(1,N+1)]
#         fixed=[False]*(N)
#         dfs(N,0,arr,False,fixed)
#         print(N,answer)
# sol()