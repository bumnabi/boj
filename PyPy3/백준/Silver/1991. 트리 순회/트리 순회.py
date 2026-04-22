#중위순회 : left,root, right 순 
def inorder(node):
    if node=='.':
        return 
    
    inorder(tree[node][0])
    print(node,end='')
    inorder(tree[node][1])

#전위 순회 : root, left, right 순
def preorder(node):
    if node=='.':
        return 
    
    print(node,end='')
    preorder(tree[node][0])
    preorder(tree[node][1])

#후위 순회 : left, right,root 순
def postorder(node):
    if node=='.':
        return 
    
    postorder(tree[node][0])
    postorder(tree[node][1])
    print(node,end='')

tree={}
for _ in range(int(input())):
    a,b,c=input().split()
    tree[a]=[b,c]

preorder('A')
print()
inorder('A')
print()
postorder('A')
print()