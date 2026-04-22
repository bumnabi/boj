def dic_add(dic,key, v):
  if key in dic:
    dic[key]+=v
  else:
    dic[key]=v

def get_max(dict):
  temp,rtn=0,0
  for key in sorted(dict.keys()):
    temp+=dict[key]
    rtn=max(rtn,temp)
  return rtn

N=int(input())

x_dic={}
y_dic={}
base_x,base_y=map(int,input().split())
p_x,p_y=base_x,base_y
for i in range(N):
  if i==N-1:
    x,y=base_x,base_y
  else:
    x,y=map(int,input().split())

  if p_x==x:
    dic_add(y_dic,min(p_y,y),1)
    dic_add(y_dic,max(p_y,y),-1)
  else:
    dic_add(x_dic,min(p_x,x),1)
    dic_add(x_dic,max(p_x,x),-1)

  p_x,p_y=x,y

ans_x=get_max(x_dic)
ans_y=get_max(y_dic)

print(max(ans_x,ans_y))