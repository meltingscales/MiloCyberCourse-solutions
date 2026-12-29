"""L16: GIVEN. The blocks, the recipes and the sizes. You may change them, and paint other pictures: they're in the folder pictures (16 x 16 pixels, 24-bit BMP)."""

WIDE, TALL = 48, 24     # the world: 48 x 48 blocks, and 24 high
WATER = 6               # low ground is filled with water up to this height
SLOTS = 8               # slots in your bag
REACH = 5               # so far you can dig and build
FAR = 26                # so far you can see. Smaller is faster

# name: the pictures for the top, for the four sides, and for the bottom
BLOCKS = {
    "grass": ("grass", "grass_side", "earth"),
    "earth": ("earth", "earth", "earth"),
    "stone": ("stone", "stone", "stone"),
    "sand": ("sand", "sand", "sand"),
    "water": ("water", "water", "water"),
    "trunk": ("trunk_top", "trunk", "trunk_top"),
    "leaves": ("leaves", "leaves", "leaves"),
    "crystal": ("crystal", "crystal", "crystal"),
    "base": ("base", "base", "base"),
    "boards": ("boards", "boards", "boards"),
    "bricks": ("bricks", "bricks", "bricks"),
    "tiles": ("tiles", "tiles", "tiles"),
    "lamp": ("lamp", "lamp", "lamp"),
}
GLOWS = {"lamp", "crystal"}     # these are bright at night, too

RECIPES: list[dict] = [
    {"makes": "boards", "many": 4, "needs": {"trunk": 1}},
    {"makes": "bricks", "many": 4, "needs": {"earth": 2, "sand": 2}},
    {"makes": "tiles", "many": 4, "needs": {"stone": 4}},
    {"makes": "lamp", "many": 2, "needs": {"crystal": 1, "boards": 2}},
]
