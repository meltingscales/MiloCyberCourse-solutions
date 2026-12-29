# 50 guests, and 8 of them fit at a table. math.ceil rounds up to a whole number.
# It should print:
#   Tables needed: 7
import math
guests = 50
seats = 8
print("Tables needed:", math.ceil(guests / seats))
