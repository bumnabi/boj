l=[]
while True:
    try:
        l+=input().split()
    except:
        break

ans=[]
for i in l[1:]:
    ans.append(int(i[::-1]))
ans.sort()
print(*ans,sep='\n')