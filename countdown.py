import time

print("Welcome to the Countdown Timer")
print("------------------------------")

# Ask user for input
seconds = int(input("Enter countdown time in seconds: "))

print(f"Countdown started for {seconds} seconds!")

# Countdown loop
while seconds > 0:
    mins = seconds // 60          # Calculate minutes
    secs = seconds % 60           # Calculate remaining seconds
    timer = f"{mins:02d}:{secs:02d}"  # Format as MM:SS
    print(timer, end="\r")        # Print on same line
    time.sleep(1)                 # Wait 1 second
    seconds -= 1

print("Time's up!")
