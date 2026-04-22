#대피소
# 입력을 받는다. n=집의 개수, k=대피소의 개수
n,k = map(int, input().split() )
# 집들의 x,y 좌표를 2차원 리스트 형태로 갖고 있는다. 
# ex) [ [1, 5],[3,0],[3,3],[6,12],[8,9]]
l = []
for i in range(n):
    axis = list(map(int, input().split()))
    l.append( axis)

# n,k = 5, 3
# l = [ [1, 5],[3,0],[3,3],[6,12],[8,9]]

# dis : 각 집이 대피소일때의 각 집들과의 거리
dis = []
# dis_ans : 경우의 수별로 최대값 정보를 저장한다
dis_ans = []

# 각집이 대피소 일때의 거리를 모두 구한다.  
for i in range(len(l)):
    temp = []
    for j in range(len(l)):
        # x 좌표간의 거리 및 y 좌표간의 거리의 합을 구한다. 
        temp.append( abs( l[i][0]-l[j][0] ) + abs(l[i][1]-l[j][1]) )
        #print (l[i], l[j])
    #print(temp)
    dis.append(temp)
#print(dis)

# k값에 따라서 경우의 수별로 가장 큰값을 구한다. 
if k ==  1 :
    for j in range(len(dis)):
        dis_ans.append( max(dis[j]))

# 대피소가 2개인 경우 모든 경우의 수를 구한다.  
# 대피소가 j, l 일때 두 대피소중 가까운 거리를 temp에 담고 그중에서 가장 큰값을 dis_ans에 담는다.
elif k == 2 :
    for j in range(len(dis)):
        for l in range(j+1,len(dis)):
            temp  = []
            for n in range(len(dis[l])):
                temp.append( min(dis[j][n],dis[l][n]) )
            #print(temp)
            dis_ans.append( max(temp) )

# 대피소가 3개인 경우 모든 경우의 수를 구한다.  
# 대피소가 j, l,m 일때 세 대피소중 가까운 거리를 temp에 담고 그중에서 가장 큰값을 dis_ans에 담는다.
elif k == 3 :
    for j in range(len(dis)):
        for l in range(j+1,len(dis)):
            for m in range(l+1, len(dis)):
                temp  = []
                for n in range(len(dis[l])):
                    temp.append( min(dis[j][n],dis[l][n], dis[m][n]) )
                #print(dis[j],dis[l], dis[m])
                #print(temp, max(temp) )
                dis_ans.append( max(temp) )


# dis_ans 중 가장 작은값을 구한다.
#print(dis_ans)
print(min(dis_ans))