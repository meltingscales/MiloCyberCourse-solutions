# Version B, part 2. The total is wrong, and there's no error message. On paper it's like this:
#   24 guests and 6 helpers = 30 people    2 drinks each = 60 drinks    10 are left from last year, so buy 50
#   50 drinks of 3 = 150    the deposit is a tenth = 15    together = 165
# Repair the one line that is wrong. Use the debugger.
guests = 24
helpers = 6
people = guests + helpers
drinks = people * 2
buy = drinks - 10
cost = buy * 3
deposit = cost / 10
total = cost + deposit
print("Together:", total)
