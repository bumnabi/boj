#22864 피로도, 브론즈 2
DEBUG = False
a,b,c,m =map(int,input().split())

# a=피로도 증가치
# b=일처리양
# c=피로도 감소치
# m=피로도 한계치 (넘을수 없다)

fatigue = 0
ans = 0 
for i in range(24):
    
    if fatigue + a > m:
        if DEBUG: print(i,'rest',fatigue,a)
        fatigue -= c 
        fatigue=max(fatigue,0)
    else:
        fatigue+=a 
        ans +=b 
        if DEBUG: print(i,'work',fatigue,ans)

print(ans)