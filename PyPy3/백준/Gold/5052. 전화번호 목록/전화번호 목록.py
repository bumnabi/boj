def check(arr):
  for i in range(len(arr)):
    for j in range(i+1,len(arr)):
      if arr[i] == arr[j][:len(arr[i])]:
        return 'NO'
  return 'YES' 

for _ in range(int(input())):
  arr=[input() for _ in range(int(input()))]
  arr.sort(key=len)

  print( check(arr))