#다른 풀이를 참고해서 구현해봄
#알파벳 26개 각각의 합계를 저장
sums=[0]*26
N=int(input())
for _ in range(N):
    #문자열을 reverse
    s=input()[::-1]
    #각 문자열의 10**index 하여 자리별 숫자의 개수가 sums에 구해진다.
    #BBA 라면 B는 1의자리, 10의 자리 = 10**0 + 10**1 = 11 
    #A는 100의 자리 = 10**2 = 100 
    for i,v in enumerate(s):
        sums[ord(v)-65] += 10**i
#내림차순 정렬
sums.sort(reverse=True)
#큰값부터 9를 할당하여 곱하고 누적하여 출력
ans,v=0,9
for n in sums:
    ans+=n*v
    v-=1

print(ans)