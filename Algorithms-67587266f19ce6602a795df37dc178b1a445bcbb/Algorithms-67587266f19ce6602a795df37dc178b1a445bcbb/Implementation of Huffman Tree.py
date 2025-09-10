import heapq

class node:
  def __init__(self,freq,char,left=None,right=None):
    self.freq=freq
    self.char=char
    self.left=left
    self.right=right
  def __lt__(self,other):
     return self.freq<other.freq

  def create_tree(chars,frequences):
    nodes=[]
    for i in range(len(chars)):
      heapq.heappush(nodes,(node(frequences[i],chars[i])))
      
    while (len(nodes)>1):
      left=heapq.heappop(nodes)
      right=heapq.heappop(nodes)
      
      newnode=node(left.freq+right.freq,None,left,right)
      heapq.heappush(nodes,newnode)

    return nodes
 
chars = ['a', 'b', 'c', 'd', 'e', 'f'] 
frequences = [5, 9, 12, 13, 16, 45] 
root=create_tree(chars,frequences)



