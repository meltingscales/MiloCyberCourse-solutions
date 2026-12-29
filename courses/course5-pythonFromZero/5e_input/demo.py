city = input("In which city is your office? ")
room = input("Which room? ")

city = city.strip()
room = room.strip().upper()
print(f"Send the parcel to {city}, room {room}.")
print(f"The label has {len(city)} letters for the city.")
