mii=lambda : map(int,input().split())

def init(node,start,end):
    if start==end:
        tree[node]=arr[start]
        return tree[node]

    mid=(start+end) // 2 
    tree[node]=init(node*2,start,mid)+init(node*2+1,mid+1,end)
    return tree[node]

def propograte(node, left, right):
    if lazy[node]:
        tree[node] += (right-left+1) * lazy[node]

        if left != right:
            lazy[2*node]+= lazy[node]
            lazy[2*node+1] += lazy[node]
        lazy[node]=0

def update(node,start,end,left,right,diff):
    propograte(node,start,end)
    if right<start or left > end:
        return 
    
    if left<=start and end<=right:
        lazy[node] += diff 
        propograte(node,start,end)
        return 
    
    mid=(start+end) // 2 
    update(node*2, start, mid, left, right, diff )
    update(node*2+1, mid+1, end, left, right, diff)

    tree[node]=tree[node*2] + tree[node*2+1]
    return

def query(node,start,end,left,right):
    propograte(node,start,end)
    if right < start or end < left:
        return 0
    if left<=start and end <=right:
        return tree[node]
    
    mid=(start+end) // 2 
    q1=query(node*2, start, mid, left, right)
    q2=query(node*2+1,mid+1,end,left,right)

    return q1+q2

N,M,K=mii()

tree = [0] * (4 * N)
lazy = [0] * (4 * N)

arr=[]
for _ in range(N):
    arr.append(int(input()))

#inin tree
init(1,0,N-1)

#operation
for _ in range(M+K):
    c=tuple(mii())

    if c[0]==1:
        update(1,0,N-1,c[1]-1,c[2]-1,c[3])
    else:
        print(query(1,0,N-1,c[1]-1,c[2]-1))