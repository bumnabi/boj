#q를 만들고 입력값 문자를 하나씩 옮기며 PPAP가 나오면 P로 치환한다.
q=[]
s=input()
for c in s:
    #입력 문자열을 q에 추가
    q.append(c)
    #마지막 4글자가 PPAP면 P로 치환(마지막 PAP를 pop)
    if ''.join(q[-4:])=='PPAP':
        for i in range(3): q.pop()
#q의 값이 P라면 PPAP 그렇지 않으면 NP
print('PPAP' if ''.join(q)=='P' else 'NP')