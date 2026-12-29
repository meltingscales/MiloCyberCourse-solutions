free = int(input("How many percent of the disk are free? "))
is_server = input("Is it a server (yes/no)? ").strip().lower() == "yes"

if free < 5:
    print("RED: free some space now.")
elif free < 20 and is_server:
    print("YELLOW: plan a bigger disk.")
elif free < 10:
    print("YELLOW: tidy up this week.")
else:
    print("GREEN: nothing to do.")

print("Check finished.")
