"""5m: reference solution."""


def mail_address(name, domain):
    return f"{name}@{domain}".lower()


def priority(people, stopped):
    if people >= 10 and stopped:
        return "high"
    if people >= 10 or stopped:
        return "medium"
    return "low"


def average(minutes):
    if len(minutes) == 0:
        return 0
    total = 0
    for value in minutes:
        total += value
    return total / len(minutes)


print(mail_address("Ada", "Example.com"))
print(priority(25, True))
print(priority(1, True))
print(priority(3, False))
print(average([10, 20, 60]))
print(average([]))
