from collections import Counter

#펠린드롬인지 아닌지 판단
def is_valid(d,name):
  if len(name)%2==0: # 전체 길이가 짝수면 각 알파벳 갯수가 짝수여야 한다.
    for v in d.values():
        if v%2==1: return False 
  else: # 전체 길이가 홀수면 갯수가 홀수인 알파벳 갯수는 하나이거나 없어야 한다.
    odd_cnt=0 
    for v in d.values():
        if v%2==1: odd_cnt += 1
    if odd_cnt >= 2: return False
  return True

#name으로 팰리드롬을 조립 후 return 
def make_Palindrome(d,name):
  rtn=last=''
  #키 값을 알파벳 순으로 정렬하고 절반을 조립
  for key in sorted(d.keys()):
    if d[key]>1: # 각 알파벳이 2 이상 짝수 갯수이면 (2이상이면 검사를 안해도 짝수) 
      cnt=d[key]//2   
      rtn += key*cnt  # 절반길이 만큼 문자열 조립
      d[key]-=cnt*2   # dictionary에서 조립한 문자열 만큼 minus 

    # 문자열 갯수가 1개 짜투리는 마지막 글자가 된다
    if d[key]==1:  
      last = key
  #리턴값 조립 ( 절반 + 마지막글자 + 절반 리버스 )
  return rtn + last + rtn[::-1]

######################################
#입력 및 count 
name=input()
d=Counter(name)

#함수 호출 
if not is_valid(d,name):
  print("I'm Sorry Hansoo")
else:
  print(make_Palindrome(d,name))
