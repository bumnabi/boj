import sys
from bisect import bisect_left

input = sys.stdin.read

def main():
    data = input().splitlines()
    N, Q = map(int, data[0].split())
    
    V = []
    for i in range(1, N+1):
        a, x = map(int, data[i].split())
        V.append((x, a))
    
    V.sort()
    
    S0 = [0] * (N + 1)
    S1 = [0] * (N + 1)
    
    for i in range(1, N+1):
        x, a = V[i-1]
        S0[i] = S0[i-1] + a
        S1[i] = S1[i-1] + a * x
    
    results = []
    for i in range(N + 1, N + Q + 1):
        q = int(data[i])
        p = bisect_left(V, (q, -1))
        
        result = S1[N] - S0[N] * q - 2 * (S1[p] - S0[p] * q)
        results.append(str(result))
    
    sys.stdout.write("\n".join(results) + "\n")

if __name__ == "__main__":
    main()
