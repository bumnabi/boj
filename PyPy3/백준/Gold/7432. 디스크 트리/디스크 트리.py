class Node:
    def __init__(self,text):
        self.child={}
        self.text=text
    
    def add(self,key,node):
        if key not in self.child:
            self.child[key]=node
        return node

    def ischild(self,key):
        return key in self.child
            
    def getChild(self,key):
        if key in self.child:
            return self.child[key]
        else:
            return None
        
class Tree:
    def __init__(self):
        self.head=Node('head')

    def add_node(self,path):
        node=self.head
        for key in path:
            if node.ischild(key):
                node = node.getChild(key)
            else:
                node = node.add(key,Node(key))
    
    def print(self,node=None,depth=-1):
        if node: print(' '*depth+node.text)
        if node==None: node=self.head
        for key in sorted(node.child):
            self.print(node.getChild(key),depth+1)

if __name__=='__main__':
    tree=Tree()
    for _ in range(int(input())):
        path=input().split('\\')
        tree.add_node(path)

    tree.print()