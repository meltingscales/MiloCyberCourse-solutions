"""Demo for D9: how long does one guess take? And what does a salt do?

Run it in the folder trackD-webSecurity:  py D9_secrets_and_errors/demo.py
"""
import hashlib
import secrets
import time


def slow_hash(password: str, salt: bytes) -> str:
    """scrypt needs time and memory on purpose. n=2**14 is quick enough for a lesson."""
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1).hex()


print("The same password, for two people, each with their own salt:")
for name in ("ada", "ben"):
    salt = secrets.token_bytes(16)
    print(f"  {name}: salt {salt.hex()[:12]}...  hash {slow_hash('sunshine', salt)[:24]}...")

salt = secrets.token_bytes(16)
again = slow_hash("sunshine", salt) == slow_hash("sunshine", salt)
print("The same password and the SAME salt give the same hash:", again)

start = time.perf_counter()
for _ in range(100_000):
    hashlib.sha256(b"sunshine").hexdigest()
fast = (time.perf_counter() - start) / 100_000

start = time.perf_counter()
for _ in range(5):
    slow_hash("sunshine", salt)
slow = (time.perf_counter() - start) / 5

print(f"One guess with SHA-256: {fast * 1000:.4f} ms")
print(f"One guess with scrypt:  {slow * 1000:.1f} ms")
print(f"So scrypt makes guessing about {slow / fast:,.0f} times slower")
