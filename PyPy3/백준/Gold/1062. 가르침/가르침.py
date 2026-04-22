from itertools import combinations

def sol():
    words=[]
    for i in range(N):
        #입력에서 필수 문자열 set('anta'+'tica')을 제외한 집합을 구한다
        a = set(input())-set('acint')
        #집합길이가 K-5 보다 작을 때 words에 추가, K-5보다 크다면 배울수 없는 단어
        if len(a)<=K-5:
            words.append(a)

    if K < 5: return 0 

    #26개 알파벳중 필수 알파벳을 제외한 나머지를 구한다.
    alphabet=set('abcdefghijklmnopqrstuvwxyz')-set('acint')
    ans=0

    # 나머지 알파벳으로 만들수 있는 
    # K-5 길이의 후보 알파벳(candidate_alphabets)을 구한다.
    for j in combinations(alphabet, K-5):
        cnt=0
        candidate_alphabets=set(j)
        # 후보 알파벳으로 몇개의 단어를 배울 수 있는지 카운트 한다. 
        # w가 candidate_alphabets의subset(부분집합이면) +1
        for w in words:
            if w.issubset(candidate_alphabets): cnt+=1 

        ans=max(cnt,ans)
    return ans

N,K=map(int,input().split())
print(sol())