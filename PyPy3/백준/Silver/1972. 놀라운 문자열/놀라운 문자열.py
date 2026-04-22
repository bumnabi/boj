def fn(s):
    for i in range(1,len(s)):
        dic={}
        for j in range(i-i,len(s)-1):
            if j+i <= len(s)-1:
                #print(i,'-', j,j+i, s[j]+s[j+i])
                key=s[j]+s[j+i]

                if key in dic:
                    return False 
                else:
                    dic[key]=1 
    return True 

while True:
    i=input()
    if i=='*': break 
    
    if fn(i):
        print(f'{i} is surprising.')
    else:
        print(f'{i} is NOT surprising.')