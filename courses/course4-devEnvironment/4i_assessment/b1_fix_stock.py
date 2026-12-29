# Version B, part 1. This program has three mistakes. Repair them one at a time. It should print:
#   Stock list
#   Shelf: North wall
#   Lamps: 18
#   Boxes of lamps: 3
lamps = 18
boxes = lamps // 6
print("Stock list")
shelf = open("b1_shelf.txt", encoding="utf-8").read().strip()
print("Shelf:", shelf)
print("Lamps:", lamps)
print("Boxes of lamps:", boxes)
