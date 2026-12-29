"""Five small websites with TLS, all inside your own program, only reachable from your own computer (127.0.0.1).

    from practice_tls import TRUSTED, start_sites
    sites = start_sites()            # {"shop.example": 50123, ...}: the name and the port of each website

They stop when your program ends. Their certificates and their private key are in the folder certs/, for everybody to see:
that's fine for practice, and never for anything else. You don't have to read this file for the lesson.
"""
import socket
import ssl
import threading
from collections.abc import Callable
from pathlib import Path

CERTS = Path(__file__).resolve().parent / "certs"
KEY = CERTS / "practice-key.pem"
TRUSTED = str(CERTS / "practice-ca.pem")

SITES = {   # the name that you visit: the certificate that the website shows
    "shop.example": "shop.pem",
    "old.example": "old.pem",
    "printer.example": "self-signed.pem",
    "bank.example": "shop.pem",
    "stranger.example": "stranger.pem",
}


def _listen() -> tuple[socket.socket, int]:
    server = socket.create_server(("127.0.0.1", 0))      # port 0: the computer picks a free one
    return server, server.getsockname()[1]


def _in_background(work: Callable[..., None], *args: object) -> None:
    threading.Thread(target=work, args=args, daemon=True).start()


def _answer(line: socket.socket, name: str, context: ssl.SSLContext | None) -> None:
    """One visitor: do the handshake (if there's a context), read the question, and answer it."""
    try:
        line.settimeout(10)
        if context:
            line = context.wrap_socket(line, server_side=True)
        with line:
            if line.recv(1000):
                line.sendall(f"Hello from {name}".encode("utf-8"))
    except OSError:
        pass        # the visitor didn't like the certificate, and hung up
    finally:
        line.close()


def _serve(server: socket.socket, name: str, context: ssl.SSLContext | None) -> None:
    while True:
        line, _ = server.accept()
        _in_background(_answer, line, name, context)


def start_site(name: str, certificate: str | None = None) -> int:
    """Start one website, and give back its port. Without a certificate it speaks plain text, without TLS."""
    context = None
    if certificate:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(CERTS / certificate, KEY)
    server, port = _listen()
    _in_background(_serve, server, name, context)
    return port


def start_sites() -> dict[str, int]:
    """Start all five websites. Gives back a dictionary: name -> port."""
    ports = {}
    for name, certificate in SITES.items():
        ports[name] = start_site(name, certificate)
    return ports


def _copy(source: socket.socket, target: socket.socket, seen: bytearray) -> None:
    try:
        while data := source.recv(4096):
            seen.extend(data)
            target.sendall(data)
        target.shutdown(socket.SHUT_WR)
    except OSError:
        pass


def start_listener(port: int) -> tuple[int, bytearray]:
    """Somebody on the way: passes everything on to `port`, and keeps a copy. Gives back their own port, and the copy (it grows)."""
    server, own_port = _listen()
    seen = bytearray()

    def work() -> None:
        while True:
            visitor, _ = server.accept()
            site = socket.create_connection(("127.0.0.1", port), timeout=10)
            _in_background(_copy, visitor, site, seen)
            _in_background(_copy, site, visitor, seen)

    _in_background(work)
    return own_port, seen
