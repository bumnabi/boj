h,m,s=map(int,input().split())
cook=int(input())

secs = h*3600 + m*60 + s + cook

h = (secs//3600) % 24
secs = secs % 3600

m = secs // 60
s = secs % 60

print(h,m,s)