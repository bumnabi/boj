h,m=map(int,input().split())
t_min=h*60+m-45
if t_min<0:
  t_min+=24*60
print(t_min//60,t_min%60)