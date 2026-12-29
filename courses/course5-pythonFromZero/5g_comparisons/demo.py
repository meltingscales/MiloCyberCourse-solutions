free_gb = int(input("Free space on the disk, in GB? "))
answer = input("Is the backup disk connected (yes/no)? ")

enough = free_gb >= 50
connected = answer.strip().lower() == "yes"
print(f"Enough space: {enough}")
print(f"Connected: {connected}")
print(f"Exactly 50: {free_gb == 50}")
