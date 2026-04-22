
st = [] 
n,x = map(int, input().split())

# n,x= 3, 8
# st = [[2, 1], [6, 3], [4, 4]]

for i in range(n):
    s,t = map(int, input().split())
    st.append([s,t])


# print(n,x)
# print(st)

# 최대값 찾는 알고리즘을 사용해야 한다
# 도착가능한 시간중 가장 큰 S를 찾아야 한다. 
# 만족하는값이 없을때는 S==-1을 출력한다.
max_s = -1
for s,t in st:
    if s+t <= x:
        if s > max_s:
            max_s = s 

print(max_s)