"""5o: reference solution."""


def count_visitors(addresses: list[str]) -> int:
    return len(set(addresses))


def blocked_visitors(addresses: list[str], blocklist: list[str]) -> list[str]:
    return sorted(set(addresses) & set(blocklist))


def split_ports(services: list[tuple[str, bool]]) -> tuple[list[str], list[str]]:
    open_names = []
    closed_names = []
    for name, is_open in services:
        if is_open:
            open_names.append(name)
        else:
            closed_names.append(name)
    return open_names, closed_names


visitors = ["192.0.2.7", "198.51.100.4", "192.0.2.7", "203.0.113.50", "192.0.2.7"]
print(count_visitors(visitors))
print(blocked_visitors(visitors, ["203.0.113.50", "192.0.2.7", "192.0.2.99"]))
is_open, is_closed = split_ports([("ssh", True), ("telnet", False), ("https", True)])
print(is_open)
print(is_closed)
