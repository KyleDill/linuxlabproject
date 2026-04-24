import sys

shift = int(sys.argv[1])

text = sys.stdin.read().upper()

encoded_chars = []
for char in text:
  if 'A' <= char <= 'Z':
    shifted_ord = (ord(char) - ord('A') + shift) % 26
    shifted_char = chr(shifted_ord + ord('A'))
    encoded_chars.append(shifted_char)

line_blocks = []
for i in range(0, len(encoded_chars), 5):
  block = "".join(encoded_chars[i:i+5])
  line_blocks.append(block)

  if len(line_blocks) == 10:
    print(" ".join(line_blocks))
    line_blocks = []

if line_blocks:
  print(" ".join(line_blocks))