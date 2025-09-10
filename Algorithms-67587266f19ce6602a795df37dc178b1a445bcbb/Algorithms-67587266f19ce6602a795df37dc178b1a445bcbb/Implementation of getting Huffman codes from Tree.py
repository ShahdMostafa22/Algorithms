def huffcodes(node,current_code='',codes={}):
     if node is None:
       return 
     if node.char is not None:
       codes[node.char]=current_code
       
       huffcodes(node.left,current_code+'0',codes)
       huffcodes(node.right,current_code+'1',codes)
       return codes 
chars = ['a', 'b', 'c', 'd', 'e', 'f'] 
frequences = [5, 9, 12, 13, 16, 45] 
root=create_tree(chars,frequences) 
print(huffcodes(root[0]))
#{'f': '0', 'c': '100', 'd': '101', 'a': '1100', 'b': '1101', 'e': '111'}