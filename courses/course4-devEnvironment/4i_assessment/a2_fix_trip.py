# Version A, part 2. The total is wrong, and there's no error message. On paper it's like this:
#   3 nights of 80 = 240    2 meals a day for 3 days = 6 meals    6 meals of 15 = 90
#   240 + 90 = 330    a third of that is paid in advance = 110    still to pay = 220
# Repair the one line that is wrong. Use the debugger.
nights = 3
room = 80
hotel = nights * room
meals = 2 * nights
food = meals * 15
costs = hotel + food
advance = costs / 3
rest = costs - advance
print("Still to pay:", rest)
