# 첫번째 마지막 항목을 뺀 나머지 항목들을 순차적으로 제거하며 재귀호출
# 즉, 모든 경우들을 다 해보고 최대값을 찾는다. 
# 최대 개수 10개일때 11만정도의 경우의 수
def solve(l,energy):
  global ans
  #남은 항목이 2개이면 더이상 재귀호출하지 않고, 현재 energy와 ans비교
  if len(l)==2:
    ans=max(ans, energy)
    return
  
  for i in range(1,len(l)-1):
    v=l.pop(i)
    solve(l,energy+l[i-1]*l[i])
    l.insert(i,v)

N=int(input())
marble=list(map(int,input().split()))
ans=0
solve(marble,0)
print(ans)