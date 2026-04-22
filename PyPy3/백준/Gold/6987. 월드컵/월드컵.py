from itertools import permutations as perm
#입력 l 대진표를 만들 수 있으면 1, 아니면 0 return
def solve(l):
    P=[]
    #입력값을 3자리씩 끊어서 팀별로 중복없는 순열을 만든다.
    #예를들면 2승 1무 2패는 1 1 0 -1 -1 
    # 4승 1패는 1 1 1 1 -1 
    # 승:1,패:-1,무:0
    # 1 1 1 1 0 으로 순열을 만들면 같은 값이 여러번 생성되기 때문에 집합으로 중복제거
    for i in range(0,18,3):
        a,b,c=l[i:i+3]

        if (a+b+c)!=5: return 0
        k=[1]*a + [0]*b + [-1]*c

        no_dup_p=set()
        for i in perm(k,5):
            no_dup_p.add(i)
        
        P.append(no_dup_p)

    # dfs 탐색으로 모든 조합을 만들어본다
    def dfs(i):
        #i==6이라면 모든 대진표가 만족된 상황
        if i>=6: return True

        #팀별 경기결과 순열(permuation)을 순차적으로 대진표에 넣는다.
        # 이전결과와 충돌없을 때까지 계속 반복한다 
        for data in P[i]:
            data=list(data)
            #arr에 승,무,패 값을 순서대로 채운다.
            for j in range(6):
                # C:C 처럼 같은팀은 pass 
                if i==j: continue
                v=data.pop(0)
                #9면 경기결과가 빈상태이므로 바로 채운다.
                if arr[i][j]==9: 
                    arr[i][j]=v  #i팀의 j팀에 대한 경기결과 입력
                    arr[j][i]=-v #j팀의 입장에서는 경기결과가 반대
                #이미 다른팀에서 결과를 입력한 상태일때 V와 일치해야 유효한 대진
                elif arr[i][j]!=v:
                    break
            else:
                # for문에서 break가 없는경우 : 대진표가 충돌없이 잘 입력된 경우
                # 재귀호출하여 다음팀 입력
                if dfs(i+1): return True
                # 다음팀이 입력 실패한 경우 입력값 「 모양으로 복구
                # 다음 경기결과 입력해본다 
                # i-----
                # |
                # |
                for x in range(i+1,6):
                    arr[i][x]=9
                    arr[x][i]=9
        return False    

    arr=[[9]*6 for _ in range(6)]
    return int(dfs(0))

for _ in range(4):
    l=list(map(int,input().split()))
    print(solve(l), end=' ')