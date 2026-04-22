def solution(n,nums):
    #star = [' '] * n
    ans = sum(nums)
    idx=0
    for i in range(1,n):
        if nums[i] != 0:
            idx = i - 1
            break
    
    # skip은 0을 skip 하기 위한 구분용도로 사용된다. 처음에는 skip 하지 않고, 토글하며 skip
    skip = False 
    for i in range(n):
        if nums[ (i+idx)%n] == 0:
            if not skip:
                #star[(i+idx)%n] = '*'
                ans += 1     
                
                # i가 마지막 항목이고 0일때, 다음 항목도 0이면 -1 해준다(개미가 살수 없는 집이다)
                if i == n-1 and nums[(i+1+idx)%n] == 0: 
                    ans -= 1 
                    #print('**************')
            skip = not skip
        else:
            skip = False  
            nums[ (i+idx)%n] == '*'

    #print(*star)
    return ans

if True:
    n = int(input())
    nums = list(map(int, input().split()))

    print( solution(n,nums) )
else:

    for i in range(1, 166):
        filename = f'./s23-e-2-3/{i:02}'

        f = open(filename + '.in.txt')
        n = int(f.readline())
        nums = list(map(int, f.readline().split() ))

        f.close()

        f = open(filename + '.out.txt')
        out_answer = int(f.readline())
        f.close()

        sol_answer = solution(n,nums)
        if out_answer == sol_answer:
            print( filename, True, sol_answer )
        else:
            print( '------------>',filename, False, out_answer, sol_answer )           