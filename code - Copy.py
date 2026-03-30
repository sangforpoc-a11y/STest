# Import Python's built-in random library
import random

# 1. Random integer between 1 and 100 (inclusive)
random_int = random.randint(1, 100)
print(f"Random integer (1-100): {random_int}")

# 2. Random float between 0 and 1
random_float = random.random()
print(f"Random float (0-1): {random_float:.4f}")

# 3. Random float in a custom range (e.g., 5 to 20)
random_custom_float = random.uniform(5, 20)
print(f"Random float (5-20): {random_custom_float:.2f}")

# 4. List of 5 unique random integers (1-50)
random_list = random.sample(range(1, 51), 5)
print(f"5 unique random numbers (1-50): {random_list}")