K = int (input ())

#방향정보는 입력 받지 않고 변의 길이만 입력
L = [int(input().split()[1]) for _ in range (6)]

#변의 길이 최대값의 idx를 구한다
i = L.index (max (L))

#두개 사각형의 면적의 합을 구한다. 
print ((L [i-1] * L [i-2] + L [i-4] * L [i-5]) * K)