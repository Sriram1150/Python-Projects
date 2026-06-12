import time

time_remaining =int(input("Enter the number of seconds for the countdown timer: "))

for i in range(time_remaining, 0, -1):
    print(f"Time remaining: {i} seconds")
    time.sleep(1)

print("Time's up!")