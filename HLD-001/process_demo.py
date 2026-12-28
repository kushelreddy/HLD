import os
import time

counter = 0

print("PID:", os.getpid())
print("Parent PID:", os.getppid())


while True:
    counter += 1

    print (
        f"PID: {os.getpid()}",
        f"Counter: {counter}",
        flush=True
    )

    time.sleep(2)