"""Demo for E20: the same visit without TLS and with TLS, while somebody on the way keeps a copy."""
import socket
import ssl

from practice_tls import TRUSTED, start_listener, start_site

MESSAGE = b"password=tulip\n"

# 1. Without TLS
port, seen = start_listener(start_site("plain.example"))
with socket.create_connection(("127.0.0.1", port), timeout=10) as line:
    line.sendall(MESSAGE)
    print("answer:", line.recv(1000).decode("utf-8"))
print("somebody on the way saw the password:", b"tulip" in seen)

# 2. With TLS
port, seen = start_listener(start_site("shop.example", "shop.pem"))
context = ssl.create_default_context(cafile=TRUSTED)            # whom do we trust?
with socket.create_connection(("127.0.0.1", port), timeout=10) as line:
    with context.wrap_socket(line, server_hostname="shop.example") as secure:      # the handshake happens here
        secure.sendall(MESSAGE)
        print("answer:", secure.recv(1000).decode("utf-8"))
        print("version:", secure.version())
        print("cipher:", secure.cipher()[0])
        certificate = secure.getpeercert()
print("somebody on the way saw the password:", b"tulip" in seen)
print("somebody on the way saw the name of the website:", b"shop.example" in seen)
print("the certificate is for:", certificate["subjectAltName"][0][1])
print("valid until:", certificate["notAfter"])
