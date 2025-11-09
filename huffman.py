import heapq

class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def generate_code(node, current_code, codes):
    if node is None:
        return
    if node.char is not None:
        # if tree has only one char, ensure code is at least "0"
        codes[node.char] = current_code if current_code != "" else "0"
        return

    generate_code(node.left, current_code + "0", codes)
    generate_code(node.right, current_code + "1", codes)


def huffman_encoding(text):
    if not text:
        return {}, None

    freq = {}
    for char in text:
        freq[char] = freq.get(char, 0) + 1

    heap = [Node(char, f) for char, f in freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)

        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right

        heapq.heappush(heap, merged)

    root = heap[0]
    codes = {}
    generate_code(root, "", codes)
    return codes, root


def encode_text(text, codes):
    return "".join(codes[char] for char in text)


def decode_text(encoded_text, root):
    if root is None:
        return ""
    decoded = ""
    node = root
    for bit in encoded_text:
        node = node.left if bit == "0" else node.right
        if node.char is not None:   # reached a leaf
            decoded += node.char
            node = root
    return decoded


# ---- Main ----
text = input("enter your word: ")

codes, root = huffman_encoding(text)         # unpack both returned values
encodedtext = encode_text(text, codes) if codes else ""
decodedtext = decode_text(encodedtext, root)

print("\n character | code")
print("------------------")
for char, code in codes.items():
    print(f"   {repr(char)}     |   {code}")

print("\nEncoded text:")
print(encodedtext)

print("\nDecoded text:")
print(decodedtext)
