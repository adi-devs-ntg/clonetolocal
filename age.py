# A simple program to calculate when you will turn 100 years old
import datetime

# 1. Get user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# 2. Perform the calculation
current_year = datetime.datetime.now().year
years_to_one_hundred = 100 - age
year_turned_100 = current_year + years_to_one_hundred

# 3. Display the result
print(f"\nHello {name}! You will turn 100 years old in the year {year_turned_100}.")
