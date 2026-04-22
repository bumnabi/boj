#같은 알파벳 사이에 있는 쌍이 아닌 하나의 알파벳이 있는 경우를 카운트 한다. 
#쌍이 있는 경우는 만나지 않기 때문에 카운트 하지 않는다
#그리고 마지막에 2를 나눈값을 출력한다. 왜냐하면 ABAB 처럼 한번 교차가 두번 카운트 되기 때문이다. 
S=input()
L=len(S)
ans=0
for s in range(L):
    for e in range(s+1,L):
        if S[s]==S[e]:
            t=S[s+1:e]
            for k in t:
                if t.count(k)==1:
                    ans+=1
            break
print(ans//2)