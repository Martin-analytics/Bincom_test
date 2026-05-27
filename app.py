import collections
import statistics
import random
import psycopg2
import os

# ==========================================
# DATA EXTRACTION & CLEANING
# ==========================================
data = {
    "MONDAY": "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "TUESDAY": "ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE",
    "WEDNESDAY": "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE",
    "THURSDAY": "BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
    "FRIDAY": "GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE"
}

all_colors = []
for day, color in data.items():
    colors = [c.strip().upper() for c in color.split(',')]
    all_colors.extend(colors)

# Clean typos in the dataset
cleaned_colors = ['BLUE' if c == 'BLEW' else 'ASH' if c == 'ARSH' else c for c in all_colors]

# Get frequencies for analysis
color_counts = collections.Counter(cleaned_colors)
frequencies = list(color_counts.values())

print(f"Total shirts tracked: {len(cleaned_colors)}\n")

# ==========================================
# Q1: Which color of shirt is the mean color?
# ==========================================
# Finding the mean frequency and matching the color(s) to it.
mean_freq = sum(frequencies) / len(frequencies)
mean_colors = [color for color, count in color_counts.items() if count == round(mean_freq)]

print("1. Mean Color:")
print(f"   Mean frequency is ~{round(mean_freq)}. Colors with this frequency: {', '.join(mean_colors)}")

# ==========================================
# Q2: Which color is mostly worn throughout the week? (Mode)
# ==========================================
most_worn = color_counts.most_common(1)[0][0]
print(f"2. Mostly Worn Color: {most_worn} ({color_counts[most_worn]} times)")

# ==========================================
# Q3: Which color is the median?
# ==========================================
# Sorting the colors alphabetically and finding the middle element.
sorted_colors = sorted(cleaned_colors)
mid = len(sorted_colors) // 2
median_color = sorted_colors[mid]
print(f"3. Median Color (Alphabetical sorted): {median_color}")

# ==========================================
# Q4: Get the variance of the colors
# ==========================================
# Variance of frequencies of the colors.
variance = statistics.variance(frequencies)
print(f"4. Variance of Color Frequencies: {variance:.4f}")

# ==========================================
# Q5: Probability that the color is red?
# ==========================================
red_count = color_counts.get('RED', 0)
prob_red = red_count / len(cleaned_colors)
print(f"5. Probability of Red: {prob_red:.4f} (or {prob_red * 100:.2f}%)")

# ==========================================
# Q6: Save the colours and their frequencies in PostgreSQL
# ==========================================
def save_to_postgresql(data_dict):
    print("6. Database Operation:")
    db_name = os.getenv("DB_NAME", "bincom_db")
    db_user = os.getenv("DB_USER", "postgres")
    db_pass = os.getenv("DB_PASS", "your_local_password") 
    db_host = os.getenv("DB_HOST", "localhost")
    try:
        conn = psycopg2.connect(
            dbname=db_name, 
            user=db_user, 
            password=db_pass, 
            host=db_host
        )
        cur = conn.cursor()
        
        cur.execute("""
            CREATE TABLE IF NOT EXISTS color_frequencies (
                color VARCHAR(50) PRIMARY KEY,
                frequency INTEGER
            )
        """)
        
        for color, freq in data_dict.items():
            cur.execute("""
                INSERT INTO color_frequencies (color, frequency) 
                VALUES (%s, %s) 
                ON CONFLICT (color) DO UPDATE SET frequency = EXCLUDED.frequency
            """, (color, freq))
            
        conn.commit()
        cur.close()
        conn.close()
        print("Data successfully saved to PostgreSQL.")
    except Exception as e:
        print(f" Error: {e}")
        print("   To test this function, please set up a local Postgres instance and configure the environment variables.")

save_to_postgresql(color_counts)

# ==========================================
# Q7: Recursive searching algorithm
# ==========================================
def recursive_search(array, target, index=0):
    if index >= len(array):
        return False
    if array[index] == target:
        return True
    return recursive_search(array, target, index + 1)

search_list = [10, 23, 45, 70, 11, 15]
target_num = 70
found = recursive_search(search_list, target_num)
print(f"7. Recursive Search for {target_num} in {search_list}: {'Found' if found else 'Not Found'}")

# ==========================================
# Q8: Generate random 4 digits (0s and 1s) and convert to base 10
# ==========================================
def random_binary_to_decimal():
    binary_str = "".join([str(random.randint(0, 1)) for _ in range(4)])
    decimal_val = int(binary_str, 2)
    return binary_str, decimal_val

binary_num, decimal_num = random_binary_to_decimal()
print(f"8. Random Binary: {binary_num} -> Base 10: {decimal_num}")

# ==========================================
# Q9: Sum the first 50 Fibonacci sequence
# ==========================================
def sum_first_50_fibonacci():
    a, b = 0, 1
    total_sum = 0
    for _ in range(50):
        total_sum += a
        a, b = b, a + b
    return total_sum

fib_sum = sum_first_50_fibonacci()
print(f"9. Sum of first 50 Fibonacci numbers: {fib_sum}")