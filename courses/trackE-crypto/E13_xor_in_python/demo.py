"""Demo for E13: XOR with a key that repeats."""

print("one byte:", 72 ^ 53, " and back:", 125 ^ 53)      # the H from E3

message = b"TEA AT 4"
key = b"sun"

result = []
for i in range(len(message)):
    k = i % len(key)
    result.append(message[i] ^ key[k])
    print(f"{chr(message[i])} {message[i]:3}  XOR  {chr(key[k])} {key[k]:3}  =  {result[i]:3}")

encrypted = bytes(result)
print("encrypted:", encrypted.hex())

# Somebody guesses that the message starts with "TEA":
for i in range(3):
    print("a letter of the key:", chr(encrypted[i] ^ b"TEA"[i]))
