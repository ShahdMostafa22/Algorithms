import heapq
from collections import Counter

class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq

def build_huffman_tree(frequency):
    heap = [Node(freq, char) for char, freq in frequency.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(left.freq + right.freq, None, left, right)
        heapq.heappush(heap, merged)

    return heap[0]  


def generate_codes(node, code='', huff_codes={}):
    if node is None:
        return

    if node.char is not None: 
        huff_codes[node.char] = code

    generate_codes(node.left, code + '0', huff_codes)
    generate_codes(node.right, code + '1', huff_codes)
    return huff_codes


def encode(text, huff_codes):
    return ''.join(huff_codes[char] for char in text)


def decode(encoded_text, root):
    result = []
    current = root

    for bit in encoded_text:
        current = current.left if bit == '0' else current.right

        if current.char is not None:  
            result.append(current.char)
            current = root  

    return ''.join(result)


def huffman_compression(text):
    
    frequency = Counter(text)

    root = build_huffman_tree(frequency)

    huff_codes = generate_codes(root)

    encoded_text = encode(text, huff_codes)

    decoded_text = decode(encoded_text, root)

    return encoded_text, decoded_text, huff_codes


text = "data compression with huffman"

encoded, decoded, codes = huffman_compression(text)

print("Original Text:", text)
print("Huffman Codes:", codes)
print("Encoded Text:", encoded)
print("Decoded Text:", decoded)
