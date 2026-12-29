"""Addresses that may not connect. The exercise imports this module. You don't need to change it."""

BLOCKED = {"192.0.2.66", "198.51.100.23", "203.0.113.9"}

if __name__ == "__main__":
    print(len(BLOCKED), "addresses are blocked")
