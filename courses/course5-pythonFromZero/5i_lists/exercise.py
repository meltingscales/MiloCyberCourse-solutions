"""5i: reference solution."""
ports = input("Open ports? ").split()
if "443" not in ports:
    ports.append("443")
print(f"Ports: {len(ports)}")
print(f"First: {ports[0]}")
print(f"Last: {ports[-1]}")
if "23" in ports:
    print("WARNING: telnet is open")
