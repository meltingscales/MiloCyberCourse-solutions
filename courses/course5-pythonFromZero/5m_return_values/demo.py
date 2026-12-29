"""Demo for 5m: values go into a function, and one value comes back."""


def to_hours(minutes: int) -> str:
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"


def is_well_known(port: int) -> bool:
    if port < 1024:
        return True
    return False


def show(text: str) -> None:
    print("showing:", text)


shift = to_hours(465)
print("Today's shift:", shift)
print("The meeting:", to_hours(95))

for port in [22, 8080]:
    if is_well_known(port):
        print(port, "is a well-known port")
    else:
        print(port, "can be anything")

result = show("hello")
print("show gave back:", result)
