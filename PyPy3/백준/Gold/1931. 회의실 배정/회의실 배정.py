#회의를 끝나는 시간 순으로 정렬하고, 카운트 하는것이 핵심 ! 
n=int(input())
times=[]
for i in range(n):
    s,e = map(int,input().split())
    times.append((s,e))

# 끝나는 시간을 기준으로 정렬
times.sort(key=lambda x :(x[1], x[0]))

# 회의가 끝나면 바로 이어서 시작할 수 있는 회의를 카운트 한다.
last_s,last_e=0,0
answer = 0
for start,end in times:
    #회의 시작 시간이 기존 끝나는 시간(e)보다 크거나 같으면
    if start>=last_e:
        answer += 1 
        last_e = end
        last_s = start 

print(answer)

