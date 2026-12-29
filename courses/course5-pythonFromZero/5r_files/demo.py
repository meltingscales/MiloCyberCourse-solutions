"""Demo for 5r: read a file line by line, and write a new one."""

entries = 0
names = []
with open("doors.txt", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line != "":
            time, door, name = line.split()
            entries += 1
            if door == "front":
                names.append(name)

print(entries, "entries,", len(names), "at the front door")

with open("demo_out.txt", "w", encoding="utf-8") as file:
    file.write("At the front door:\n")
    for name in names:
        file.write("- " + name + "\n")

with open("demo_out.txt", "a", encoding="utf-8") as file:
    file.write("End of the list\n")

with open("demo_out.txt", encoding="utf-8") as file:
    print(file.read())
