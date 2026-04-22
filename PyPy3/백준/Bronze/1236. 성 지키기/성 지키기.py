#세로방향 : 검사 X가 있으면 True
def sero(x):
  for y in range(H):
    if arr[y][x]=='X':
      return True 
  return False 

#가로방향 : 검사 X가 있으면 True
def garo(y):
  return 'X' in arr[y]

def sol():
  ans=0
  #가로 세로 모두 없는 점에 X를 배치 및 카운트
  for y in range(H):
    for x in range(W):
      if not garo(y) and not sero(x):
        arr[y][x]='X'
        ans+=1

  #세로 방향으로 X가 없는곳 카운트
  for y in range(H):
    if not garo(y): 
      ans+=1 

  #가로 방향으로 X가 없는곳 카운트
  for x in range(W):
    if not sero(x): 
      ans+=1 
  #결과 출력
  print(ans)

#input & init global
H,W=map(int,input().split())
arr=[list(input()) for _ in range(H)]
sol()