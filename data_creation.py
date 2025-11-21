
import os
import random

FILE_NAME = "large_numbers.txt"
NUM_LINES = 10_000_000

print(f"Creating file: {FILE_NAME} with {NUM_LINES:,} numbers...")

try:
    with open(FILE_NAME, 'w') as f:
        for i in range(NUM_LINES):
            f.write(f"{random.randint(1, 1000)}\n")
    
    print("File creation complete.")
    print(f"File size: {os.path.getsize(FILE_NAME) / (1024*1024):.2f} MB")

except Exception as e:
    print(f"An error occurred: {e}")
