import time

min_or_sec = int(input("Press 1 for minutes \n Press 2 for seconds \n"))

if min_or_sec == 1:
    time_remaining = int(input("Enter the number of minutes for the countdown timer: ")) * 60
else:
    time_remaining = int(input("Enter the number of seconds for the countdown timer: "))

for i in range(time_remaining, 0, -1):
    print(f"Time remaining: {i} seconds")
    time.sleep(1)

print("Time's up!")