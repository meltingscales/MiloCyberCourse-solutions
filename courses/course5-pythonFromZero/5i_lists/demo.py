line = input("Who is in the office today? ")
people = line.split()
print(f"{len(people)} people: {people}")
print(f"First: {people[0]}, last: {people[-1]}")

if "kim" not in people:
    people.append("kim")
    print("Kim just arrived.")

people[0] = "boss"
print(people)
