N=int(input())
ax=[ [] for i in range(41)]
ay=[ [] for i in range(41)]
for i in range(N):
  x,y=map(int,input().split())
  ax[x].append(y)
  ay[y].append(x)

  ax[x].sort()
  ay[y].sort()

ans=0
for i in range(41):
  for j in range(0,len(ax[i]),2):
    ans += (ax[i][j+1]-ax[i][j])
  
  for j in range(0,len(ay[i]),2):
    ans += (ay[i][j+1]-ay[i][j])  
  
print(ans)