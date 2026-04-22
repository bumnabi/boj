#12891 DNA 비밀번호
#실버 2

#주어진 문자열에서 ACGT 갯수를 카운트 한다.
def dna_cnt(str):
    cnt={'A':0,'C':0,'G':0,'T':0} #[0,0,0,0]
    for i in str:
        cnt[i]+= 1
    return cnt 

#주어진 갯수 정보에서 minus,plus 되는 글자를 반영한다.
#minus가 A, plus가 G라면 A개수는 1빼고,G개수는 1더한다.
def calc(cnt,minus,plus):
    cnt[minus] -= 1
    cnt[plus] += 1
    return cnt 

#slicding window가 rule을 만족하면 True
def diff(sw,rule):
    for i in 'ACGT':
        if sw[i]<rule[i]:
            return False
    return True

#값 입력
s,p=map(int,input().split())
dna=input()
a,c,g,t =map(int,input().split())
rule={'A':a,'C':c,'G':g,'T':t}

#sw 및 answer 초기화 
sw = dna_cnt(dna[:p])
answer = 1 if diff(sw,rule) else 0

#slicing window 방식으로 하나씩 더하고 뺀다
for i in range(p,s):
    sw = calc(sw, dna[i-p], dna[i])

    #현재 sw가 rule을 만족하면
    if diff(sw,rule): answer += 1 

print(answer)