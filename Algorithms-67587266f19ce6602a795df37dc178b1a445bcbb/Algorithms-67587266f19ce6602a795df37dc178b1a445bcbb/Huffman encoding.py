from collections import defaultdict
def calculate_frequences(data):
#frequences_dect= {'h': 2, 'e': 1,.......}
  frequences_dect=defaultdict(int)
  
  for char in data:
    frequences_dect[char]+=1
  return frequences_dect

text='hello huffman'
frequency=calculate_frequences(text)

def create_tree(frequency):
   nodes = [node(freq, char) for char, freqin frequency.items()]
   heapq.heapify(nodes)
   
while (len(nodes)>1):
  left=heapq.heappop(nodes)
  right=heapq.heappop(nodes)
  
  newnode=node(left.freq+right.freq,None,left,right)
  heapq.heappush(nodes,newnode)
return nodes
 root=create_tree(frequency)
 print(huffcodes(root[0]))
 {'h': '00', 'm': '010', 'f': '011', 'l': '100', 'o': '1010', 'a': '1011', 'u': '1100', 'n': '1101', ' ': '1110', 'e': '1111'}