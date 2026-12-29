# The total is wrong, and there's no error message. On paper it's like this:
#   5 hours of 40 = 200    the discount is a tenth = 20    after the discount = 180
#   the tax is a fifth of that = 36    the total = 216
# Find the first value that isn't like on paper, and repair the line that makes it.
hours = 5
rate = 40
work = hours * rate
discount = work / 10
after = work - discount
tax = after / 5
total = after + tax
print("Total:", total)
