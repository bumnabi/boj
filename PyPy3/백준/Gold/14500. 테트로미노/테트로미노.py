class answer:
    def __init__(self) -> None:
        self.value=0
        self.model=0
        self.x=0
        self.y=0
        self.dir=0
    def __str__(self) -> str:
        return f'value:{self.value} model:{self.model} y:{self.y} x:{self.x} dir:{self.dir}'

#  ****  하,우 방향만
m1=[ [[0,1,2,3],[0,0,0,0]], [[0,0,0,0],[0,1,2,3]]  ]

#  **
#  **  방향이 없어서 한가지 모양만
m2=[ [ [0,0,1,1],[0,1,0,1]]]

#   * 
# *** 하, 우 각각 대칭까지 8가지 모양
m3 = [  [[0,0,1,2],[-1,0,0,0]],[[0,0,1,2],[0,1,0,0] ],[[0,1,2,2],[0,0,0,1]],[[0,1,2,2],[0,0,0,-1]],
        [[-1,0,0,0],[0,0,1,2]],[[0,1,0,0],[0,0,1,2]],[[0,0,0,-1],[0,1,2,2]],[[0,0,0,1],[0,1,2,2]]]
#    **
#   **    하우 대칭까지 4가지 모양
m4 = [[[0,1,1,2],[0,0,1,1]],[[0,1,1,2],[0,0,-1,-1]],[[0,0,1,1],[0,1,1,2]],[[0,0,-1,-1],[0,1,1,2]]]

#     * 
#    ***    하우 대칭까지 4가지 모양
m5=[[[0,0,1,0],[0,1,1,2]],[[0,0,-1,0],[0,1,1,2]],[[0,1,1,2],[0,0,-1,0]],[[0,1,1,2],[0,0,1,0]]]
models =[m1,m2,m3,m4,m5]

# 도형 모양 체크하기 위한 테스트 코드
# import time
# def draw(m):
#     x=y=5
#     for dy,dx in m:
#         a =[[' ']*10 for _ in range(10)]
#         for ay,ax in zip(dy,dx):
#             nx=x+ax
#             ny=y+ay

#             if 0<=nx<10 and 0<=ny<10:
#                 a[nx][ny]='*'
        
#         for yy in range(10):
#             print(*a[yy])
        
#         time.sleep(1)
#draw(m3)

h,w=map(int,input().split())

arr=[]
for y in range(h):
    arr.append(list(map(int,input().split())))

ans = answer()
for y in range(h):
    for x in range(w):
        for model_id in range(len(models)):
            for dy,dx in models[model_id]:
                temp=0
                for ay,ax in zip(dy,dx):
                    ny=y+ay 
                    nx=x+ax 
                    if 0<=nx<w and 0<=ny<h:
                        temp+=arr[ny][nx]
                    else:
                        temp=0
                        break
                if ans.value<temp:
                    ans.value=temp 
                    ans.model=model_id
                    ans.x=x
                    ans.y=y 
                    ans.dir=(dy,dx)

# print(ans)
print(ans.value)