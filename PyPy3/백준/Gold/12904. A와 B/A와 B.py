#마지막 연산은 항상 끝에 반영되어 있다. 
#A라면 A를 제거,B라면 B를 제거하고 리버스를 하다보면 최초의 문자열로 돌아갈 수 있다.
#t가 empty가 된다면 만들 수 없는 경우이다. 
s,t=input(),input()
#문자열 t가 데이타가 있고 s와 t가 다른동안 반복
while t and s!=t:
  if t[-1] == 'A': t=t[:-1]
  elif t[-1] == 'B': t=t[:-1][::-1]
print(1 if t else 0)