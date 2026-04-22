#2596 대표값, 브론즈2
count=[0]*101
s=0
for i in range(10):
    t=int(input())
    count[t//10] +=1
    s+=t
#평균과 최빈값 출력
print(s//10)
print(count.index(max(count))*10)