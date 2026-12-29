seconds = 7384
minutes = seconds // 60
rest = seconds % 60
print(f"{seconds} seconds are {minutes} minutes and {rest} seconds.")

hours = minutes // 60
minutes = minutes % 60
print(f"That's {hours} h {minutes} min {rest} s.")

files = 48
print(f"{files / hours:.1f} files per hour")
