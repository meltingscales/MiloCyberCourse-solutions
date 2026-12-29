"""Demo for E19: change one letter in an encrypted order, and see what happens to it. Then add a seal."""
import hashlib
import hmac
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))   # toolbox.py and aes_block.py are in the folder above this one

from toolbox import cbc_decrypt, cbc_encrypt

key = b"nobody knows it!"
start = bytes(16)
#        0123456789012345 0123456789012345 0123456789012345
text = b"order from Milo:20 chairs, pleasto room 4 today."
message = start + cbc_encrypt(text, key, start)

changed = list(message)
changed[16] = changed[16] ^ ord("2") ^ ord("9")        # letter 16 of the text is the 2 of "20 chairs"
changed = bytes(changed)

for data in (message, changed):
    result = cbc_decrypt(data[16:], key, data[:16])
    for place in range(0, 48, 16):
        print(result[place:place + 16])
    print()

seal_key = b"a different key"
print("seal of the message:", hmac.new(seal_key, message, hashlib.sha256).hexdigest()[:16], "...")
print("seal of the change: ", hmac.new(seal_key, changed, hashlib.sha256).hexdigest()[:16], "...")
