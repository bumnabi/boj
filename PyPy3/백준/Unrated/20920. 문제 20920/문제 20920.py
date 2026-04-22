dic={}
N,M=map(int,input().split())
for _ in range(N):
    s=input()
    l=len(s)
    if l<M: continue
    if s in dic:
        dic[s] = dic[s]+1
    else:
        dic[s]=1

words=[]
for key,value in dic.items():
    words.append([key,value,len(key)])

words.sort(key=lambda x:(-x[1],-x[2],x[0]))
for x in words:
    print(x[0])