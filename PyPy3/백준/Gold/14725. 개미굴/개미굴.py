class Node:
    def __init__(self,v):
        self.child = {}
        self.value=v

    def ischild(self,son):
        return son in self.child 

    def haschild(self):
        return len(self.child) > 0
    
    def next(self,son):
        return self.child[son]
    
    def add(self,key,node):
        self.child[key]=node
        return node

class Tree:
    def __init__(self):
        self.root=Node('root')
    
    def regist(self,path):
        node=self.root

        for key in path:
            if node.ischild(key):
                node = node.next(key)
            else:
                node=node.add(key,Node(key))

    def Traversal(self,node:Node,depth):
        for key in sorted(node.child.keys() ):
            print(depth*'--'+key)
            self.Traversal(node.next(key),depth+1)

    def print(self):
        self.Traversal(self.root,0)

if __name__=='__main__':
    tree=Tree()
    for _ in range(int(input())):
        path=input().split()[1:]
        tree.regist(path)

    tree.print()
        