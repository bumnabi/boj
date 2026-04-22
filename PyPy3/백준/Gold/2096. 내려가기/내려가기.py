n=int(input())

#각 자리의 누적 최소,최대를 저장
#a최소,a최대,b최소,b최대,c최소,c최대
s=[0,0,0,0,0,0]

#n개 입력 처리
for _ in range(n):
    #입력값 a,b,c
    a,b,c=map(int,input().split())

    #위에서 가져올수 있는 값 왼쪽 4개의 최소 최대값을 a에 합한다
    m0=a + min(s[:4])
    m1=a + max(s[:4])
    #위에서 가져올수 있는 값 6개의 최소 최대값을 b에 합한다.
    m2=b + min(s)
    m3=b + max(s)
    #위에서 가져올수 있는 값 오른쪽 4개의 최소 최대값을 c에 합한다
    m4=c + min(s[2:])
    m5=c + max(s[2:])
    
    #새롭게 s를 구성한다
    s=[m0,m1,m2,m3,m4,m5]

#결과 출력
print(max(s),min(s))