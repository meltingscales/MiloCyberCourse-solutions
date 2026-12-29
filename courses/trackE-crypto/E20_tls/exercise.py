"""E20: visit five websites over TLS, and find out why four of them can't be trusted.

The websites run inside this program, on your own computer (practice_tls.py). No internet needed.
Two functions. Run the file to try them:  py exercise.py
"""
import socket
import ssl

from practice_tls import TRUSTED, start_sites

# When Python refuses a certificate, the error has a number. These are the most common ones.
REASONS = {
    10: "expired",
    18: "self-signed",
    20: "unknown issuer",
    62: "wrong name",
}


def reason(error: ssl.SSLCertVerificationError) -> str:
    """error is what Python raised, and error.verify_code is its number. Give back the text from REASONS,
    or "other" for a number that isn't in there."""
    return REASONS.get(error.verify_code, "other")


def visit(name: str, port: int, trusted: str) -> tuple[str, str]:
    """Visit the website with this name, on 127.0.0.1 and this port. trusted is the file with the certificate authority that we trust.

    Give back two values:
        "trusted" and the answer of the website (a string), or
        what `reason` says and "", if the certificate isn't right.

    Send the bytes  b"GET /\\n"  and read the answer with  recv(1000)  .
    """
    context = ssl.create_default_context(cafile=trusted)
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=10) as line:
            with context.wrap_socket(line, server_hostname=name) as secure:
                secure.sendall(b"GET /\n")
                return "trusted", secure.recv(1000).decode("utf-8")
    except ssl.SSLCertVerificationError as error:
        return reason(error), ""


def main() -> None:
    sites = start_sites()
    for name in sites:
        verdict, answer = visit(name, sites[name], TRUSTED)
        print(f"{name:20} {verdict:16} {answer}")


if __name__ == "__main__":
    main()
