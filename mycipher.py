import sys

shift = int(sys.argv[1])

text = sys.stdin.read().upper()

encoded_chars = []
for char in text:
	if 'A' <= char <= 'Z':
		shifted_ord = (ord(char) - ord('A') + shift) % 26
		shifted_char = chr(shifted_ord + ord('A'))
		encoded_chars.append(shifted_char)

