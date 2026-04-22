s=input()

ans=1
i=0
while True:
    #i번째 값이 ans에 포함되지 않으면 ans+1 한다. 
    if s[i] not in str(ans):
        ans+=1
        continue
    
    #s[i] 값이 ans에 포함되면 연속해서 몇글자가 ans에 포함되는지 판단한다.
    k=1
    #ans에 발견된 위치를 구해서 그 이후에 i+1 글자가 포함되는지 판단하는 과정을 반복한다.
    #예를 들어 s=11 이고 ans=101 일때  s의 첫번째 1은 101의 첫번째1과
    #s의 두번째1은 ans의 2번째 1과 같다고 볼수 있다. 그렇게 비교를 해야 하기 때문에 까다롭다.
    idx=str(ans).index(s[i])
    while True:
        if idx+1>=len(str(ans)): break
        if i+k>=len(s): break
        if s[i+k] in str(ans)[idx+1:]:
            idx=str(ans).index(s[i+k],idx+1)
            k+=1
        else:
            break
    #s[]에서 k개 글자와 ans가 서로 겹치는 구간이 있다. 
    i+=k
    if i>=len(s): break
    #s의 끝이 아니면 ans를 증가시킨다
    ans+=1

print(ans)