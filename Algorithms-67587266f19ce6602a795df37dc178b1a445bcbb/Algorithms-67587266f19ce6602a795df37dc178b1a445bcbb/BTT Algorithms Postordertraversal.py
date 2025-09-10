#Tree Data structure 
class Node:
  def __init__(self,data):
    self.data=data
    self.left=None
    self.right=None
    
#postorderTraversal
  def postorderTraversal(node):
    if node is None:
      return 
  
postorderTraversal(node.left)
postorderTraversal(node.right)
print(node.data,end="  ")
 
#Tree Construction
 root= Node(1)
 root.left=Node(2)
 root.right=Node(3)
 root.left.left=Node(4)
 root.left.right= Node(5)
 root.right.right= Node(6)
 
 #print Result of Traversal
 postorderTraversal(root)