def sol():
    for w in range(1,5001):
        for h in range(1,5001):
            if (w-1)*2 + (h-1)*2 == R and (w-2)*(h-2) == B:
                print(max(w,h),min(w,h))
                return
                
R,B=map(int,input().split())
sol()