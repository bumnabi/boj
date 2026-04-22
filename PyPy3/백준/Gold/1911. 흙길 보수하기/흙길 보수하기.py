import sys 
input=sys.stdin.readline
mii=lambda:map(int,input().split())
N,L=mii()
arr=[list(mii()) for _ in range(N)]
arr.sort()
end=0 #널판지의 끝(end 앞좌표까지 널판지가 있음)
ans=0
for i in range(0,N):
    c_s,c_e=arr[i]
    if c_s <= end-1: #현재 웅덩이가 마지막 널판지와 겹치면
        if end<=c_e: # 몇개의 널판지(t)가 더 필요한지 계산
            t=(c_e-end)//L + (1 if (c_e-end)%L else 0)
            end=end+L*t
            ans+=t
    else: # 현재 웅덩이가 새로운 널판지로 시작될때 몇개의 널판지(t)가 필요한지 계산
        t=(c_e-c_s)//L + (1 if (c_e-c_s)%L else 0)
        end=c_s+L*t
        ans+=t
print(ans)