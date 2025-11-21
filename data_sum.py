import tracemalloc
import time

FILE_NAME = "large_numbers.txt"

def sum_all_data_at_once():
    start_time = time.time()
    
    tracemalloc.start()
    
    total = 0
    data_list = []

    current, peak = tracemalloc.get_traced_memory()
    print(f"Initial Memory Usage: {current / 1024:.2f} KB (Peak: {peak / 1024:.2f} KB)")
    
    print("Loading all data into a list...")
    
    with open(FILE_NAME, 'r') as f:
        data_list = f.readlines()
    
    current, peak = tracemalloc.get_traced_memory()
    print(f"Memory after loading: {current / 1024:.2f} KB (Peak: {peak / 1024:.2f} KB)")

    print(f"Successfully loaded {len(data_list):,} lines into memory.")
    
    for line in data_list:
        try:
            total += int(line.strip())
        except ValueError:
            continue 
    
    current, peak = tracemalloc.get_traced_memory()
    print(f"Memory after summing: {current / 1024:.2f} KB (Peak: {peak / 1024:.2f} KB)")
    
    end_time = time.time()
    
    tracemalloc.stop()
    print("Summing complete.")
    print(f"Total Sum: {total:,}")
    print(f"Time Spent: {end_time - start_time:.4f} seconds")


if __name__ == "__main__":
    try:
        sum_all_data_at_once()
    except FileNotFoundError:
        print(f"Error: File '{FILE_NAME}' not found. Did you run 'create_data.py'?")