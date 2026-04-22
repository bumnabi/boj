import sys
import bisect

# 1. 데이타를 입력--------------------------------------------------------------
n, q = map(int, input().split())
x, y, w = [0] * n, [0] * n, [0] * n

# 상자의 x,y,w 값 입력 (임시적인 과정이며 x,y,w는 없이 바로 xv,yv에 채워도 된다.)
for i in range(n):
    x[i], y[i], w[i] = map(int, input().split())

# 2. 검색가능한 데이타 구조 만들기 ------------------------------------------------
# 변수 선언 - 200000 이어도 정상동작
# xv : 각 x좌표 축에 있는 상자들의 y좌표 및 weight
xv = [[] for _ in range(202020)]
# xv : 각 x좌표 축에 있는 상자들의 x좌표 및 weight
yv = [[] for _ in range(202020)]
# xp : 각 x좌표 축에 있는 상자들의 y좌표 
xp = [[] for _ in range(202020)]
# yp :각 y좌표 축에 있는 상자들의 x좌표 
yp = [[] for _ in range(202020)]
# xs : 각 x축에 대한 상자들의 weight 점진적 누적값 (0-> 202020 방향으로 점점 누적)
xs = [[] for _ in range(202020)]
# xs : 각 y축에 대한 상자들의 weight 점진적 누적값 (0-> 202020 방향으로 점점 누적)
ys = [[] for _ in range(202020)]


# 위에 선언된 리스트들의 데이터를 구축하기 위한 과정 
def init(arr, pos, sum):
    arr.sort()
    for p,s in arr:
        pos.append(p)
        sum.append(s)
    for i in range(1, len(sum)):
        sum[i] += sum[i-1]

#xv,yv를 먼저 만들어야 한다.
for i in range(n):
    xv[x[i]].append((y[i], w[i]))
    yv[y[i]].append((x[i], w[i]))
#만들어진 xv,yv를 바탕으로 xp,xs 및 yp,ys를 만든다.
for i in range(202020):
    init(xv[i], xp[i], xs[i])
    init(yv[i], yp[i], ys[i])

# 3. 이동 및 포인트 계산 ------------------------------------------------

# get 함수 
# 주어진 하한(l),상한(r) 좌표를 만족하는 포인트를 계산 
def get(pos, sum, l, r):
    # 주어진 pos 리스트에서 l 값으로 start index , r값으로 end index를 구한다. 
    st = bisect.bisect_left(pos, l)
    # -1 해주는 이유는 sum을 구해야 하는 마지막 index값 까지이다. 
    #bisect_right는 다음 값을 구해주는 성질이 있어서 -1
    ed = bisect.bisect_right(pos, r) - 1 

    #print(f'get() pos={pos},sum={sum},l={l},r={r},st={st},ed={ed}')
    # return sum[ed] - (sum[st-1] if st > 0 else 0) if st <= ed else 0

    if st <= ed:
        if st > 0: # st는 1 이상일때 시작점은 아이템을 얻을 수 없기 때문에 -1 한다
            return sum[ed]-sum[st-1]
        else: # st=0 경우 sum[ed] 값을 구하면 ed 까지의 아이템 합이다
            return sum[ed]
    else: # 아이템을 얻을 수 없는 경우 pos =[] or l,r 범위사이에 아이템이 없는 경우
        return 0

x, y, res = 1, 1, 0
for i in range(q):
    d, v = map(int, input().split())
    if d == 0: 
        res += get(yp[y], ys[y], x+1, x+v)
        x += v
    if d == 1:
        res += get(xp[x], xs[x], y+1, y+v)
        y += v
    if d == 2:
        res += get(yp[y], ys[y], x-v, x-1)
        x -= v
    if d == 3:
        res += get(xp[x], xs[x], y-v, y-1)
        y -= v

print(res)