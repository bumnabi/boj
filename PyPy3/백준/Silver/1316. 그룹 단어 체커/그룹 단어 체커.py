#char의 index구하기
def geti(c):
  return ord(c)-97

#문자열 s가 그룹단어인지 체크
def sol(s):
  check=[False]*26 #개별알파벳 검사를 위한 리스트
  prev=s[0]
  #문자열의 각 글자를 검사
  for a in s:
    #이전에 나왔던 글자가 개별 그룹으로 또 나오면 return False
    if check[geti(a)]: return False
    #이전 글자와 다른 글자가 나오면 이전(prev)그룹글자를 True로 표시
    if a!=prev:
      #이전 글자를 True로 표시함
      check[geti(prev)]=True
    #현재 글자를 이전글자로
    prev=a
  return True

#입력 및 sol호출
if __name__=='__main__':
  ans=0
  for _ in range(int(input())):
    if sol(input()): ans+=1 

  print(ans)