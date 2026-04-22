# 알고리즘
# target수에 가장 가까운 작은수를 빼고, 재귀호출하고 target을 찾으면 빙고
# 가장 갯수가 적은 수의 합은 큰수를 우선하여 빼고 만들어지는 첫번째 조합이다

def sol(target,nums,start_idx):
  #시작 idx부터 탐색하며 target과 같으면 빙고
  for i in range(start_idx,len(dp)):
    v=dp[i]
    if v == target:
      nums.append(v)
      nums.sort()
      print(*nums)
      return True
    elif v < target: #target과 가장 가까운 작은값을 빼고,nums에 추가하고 반복한다
      if sol(target-v,nums+[v],i+1): 
        return True

  return False

if __name__=='__main__':
  #피보나치수를 구한다
  dp=[0,1]
  for i in range(2,45):
    dp.append(dp[-1]+dp[-2])
  dp.reverse()
  dp.pop() #0을 제거
  #입력 및 함수 호출
  for _ in range(int(input())):
    sol(int(input()),[],0)