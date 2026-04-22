import bisect
def get_pn_list(n):
    array = [True for i in range(n+1)]
    for i in range(2, int(n**0.5)+1):
        if array[i] == True:
            for j in range(2*i,n+1,i):
                array[j] = False
    return [i for i in range(2,n+1) if array[i]]
pn=(get_pn_list(1299709))

for _ in range(int(input())):
  target=int(input())
  a = bisect.bisect_left(pn,target)
  if pn[a]==target:
      print(0)
  else:
      print(pn[a]-pn[a-1])