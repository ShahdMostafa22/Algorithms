#Tree Data structure 
class Node:
  def __init__(self,data):
   self.data=data
   self.left=None
   self.right=None
   
#inorderTraversal
  def inorderTraversal(node):
   if node is None:
     return 
 
inorderTraversal(node.left)
print(node.data,end="  ")
inorderTraversal(node.right)

#Tree Construction
 root= Node(1)
 root.left=Node(2)
 root.right=Node(3)
 root.left.left=Node(4)
 root.left.right= Node(5)
 root.right.right= Node(6)
 
 #print Result of Traversal
 inorderTraversal(root)
