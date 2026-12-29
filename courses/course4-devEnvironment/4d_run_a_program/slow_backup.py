# A pretend backup. It copies nothing: it only shows some text and waits.
import time
print("Backup started.")
time.sleep(2)
print("Copying file 1 of 3")
time.sleep(2)
print("Copying file 2 of 3")
time.sleep(2)
print("Waiting for a reply from the backup server...")
time.sleep(86400)
print("Copying file 3 of 3")
print("Backup finished.")
