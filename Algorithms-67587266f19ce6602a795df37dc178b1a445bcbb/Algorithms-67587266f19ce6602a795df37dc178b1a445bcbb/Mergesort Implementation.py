def mergesort(arr):
  if len(arr)<=1:
     return arr
 
  mid=len(arr)//2
  left=mergesort(arr[:mid])
  right=mergesort(arr[mid:])
  return merge(left,right)

arr=[38,27,43,3,9,82,10]
print(mergesort(arr))

def merge(left,right):
 sorted_list=[]
 i=j=0
 while i<len(left) and j<len(right):
  if left[i]<right[j]:
     sorted_list.append(left[i])
     i+=1
  else:
     sorted_list.append(right[j])
     j+=1
          
  if i==len(left):
     sorted_list.extend(right[j:])
  else:
     sorted_list.extend(left[i:])
 return sorted_list