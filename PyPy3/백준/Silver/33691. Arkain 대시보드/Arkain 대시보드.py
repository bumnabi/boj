#딕셔너리 및 리스트를 잘활용하여 문제 해결
import sys 
input=sys.stdin.readline

#초기입력
N=int(input().strip())
arr=[input().strip() for _ in range(N)]
#끝에서부터 중복없는 딕셔너리 형태로 변환
dic={}
for i in range(N-1,-1,-1):
  if arr[i] not in dic:
    dic[arr[i]]=i

#윗부분에 보일 top_list 구성
M=int(input().strip())
top_list=[]
for i in range(M):
  a=input().strip()
  v=dic[a]
  if dic[a]!=-1: #top list에 추가된 항목이 아니면(top list 항목이 중복으로 들어올 경우를 대비한 코드)
    top_list.append([v,a]) # top list에 추가 (우선순위,이름)
    dic[a]=-1 # top list 추가 항목으로 표시

#top list를 우선순위가 큰값부터 정렬하고 출력
top_list.sort(reverse=True)
# print(top_list)
for i in top_list:
  print(i[1])

#dictionry 값에서 top list 제외하고 출력
for k,v in dic.items():
  if v!=-1:
    print(k)