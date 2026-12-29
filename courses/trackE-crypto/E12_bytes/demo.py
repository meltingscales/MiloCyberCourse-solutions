"""Demo for E12: one word, written in four ways."""
import base64

word = "Tür"                        # German for door
data = word.encode("utf-8")         # text -> bytes

print("letters:", len(word), " bytes:", len(data))
print("numbers:", list(data))
print("as Python shows them:", data)
print("hex:    ", data.hex())
print("base64: ", base64.b64encode(data).decode("ascii"))

print("first byte:", data[0])        # one byte is a number
print("first two: ", data[0:2])      # a piece is bytes again

# ... and all the way back
print(bytes.fromhex("54c3bc72").decode("utf-8"))
print(base64.b64decode("VMO8cg==").decode("utf-8"))
print(bytes([84, 195, 188, 114]).decode("utf-8"))
