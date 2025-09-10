print("=== Problem 1 ===") 
city_name = "Lagos" 
population = 15_000_000
coordinates = (6.5244, 3.3792)
is_capital = False 

print(f"City: {city_name}, Type:{type(city_name)}")
print(f"Population: {population}, Type:{type(population)}")
print(f"Coordinates: {coordinates}, Type:{type(coordinates)}")
print(f"Is Capital: {is_capital}, Type:{type(is_capital)}")

area = 1000
population_density = population / area
print(f"Population Density: {population_density}people per km2")

print("\n=== Problem 2 ===")
cities = ["Lagos", "Abuja", "Kano", "Ibadan", "Port Harcourt"]
cities.append("Benin City")
cities.insert(2, "Kaduna")
if "Kano" in cities:cities.remove("Kano")
print("Length of cities list:", len(cities))
print("Cities (alphabetical):", sorted(cities))
print("Every second city:", cities[::2])

print("\n=== Problem 3 ===")
city_data = { 
    "Lagos": {"population": 15_000_000, "region": "Southwest"}, 
    "Abuja": {"population": 3_000_000, "region": "North Central"}, 
    "Kano": {"population": 4_000_000, "region": "Northwest"} 
             }
city_data["Enugu"] = {"population": 722_000, "region": "Southeast"}
city_data["Lagos"]["population"] = 16_000_000
print("City names:", list(city_data.keys()))
print("Region of Abuja:", city_data["Abuja"]["region"])
total_population = sum(info["population"] for info in city_data.values())
print("Total population across cities:", total_population)

print("\n=== Problem 4 ===")
print("Part A: For Loops")
print("Numbers 1 to 10:")
for i in range(1, 11): print(i, end="")
print()

print('Characters in "PYTHON":')
for ch in "PYTHON": print(ch, end="")
print()

sum_1_to_100 = 0
for i in range(1, 101): sum_1_to_100 += i
print("Sum of 1..100:", sum_1_to_100)

print("\nPart B: While Loops")
print("Countdown 10 to 1:")
n=10
while n >= 1: print(n, end="") 
n -= 1
print()

candidate = 1001
while candidate % 17 != 0: candidate += 1
print("First number > 1000 divisible by 17:", candidate)

print("\n=== Problem 5 ===")
def classify_temperature(temp: float) -> str: 
    if temp > 30: return "Hot"
    elif 20 <= temp <= 30: return "Warm"
    elif 10 <= temp <= 19: return "Cool"
    else: return "Cold"
for t in [35, 25, 15, 5]: print(f"Temperature {t}oC: {classify_temperature(t)}")

print("\n=== Problem 6 ===")
import math
def calculate_distance(x1, y1, x2, y2) -> float: return math.hypot(x2 - x1, y2 - y1)
print("Distance between (0, 0) and (3, 4):", calculate_distance(0, 0, 3, 4))

def greet_user(name: str, greeting: str = "Hello") -> str: return f"{greeting}, {name}!"
print(greet_user("John"))
print(greet_user("Mary", "Hi"))

from typing import List, Tuple

def analyze_numbers(numbers: List[float]) -> Tuple[float, float, float]:
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers) if numbers else float("nan")
    return minimum, maximum, average

nums = [10, 25, 30, 15, 40]
mn, mx, avg = analyze_numbers(nums)
print(f"Analyze {nums} -> min: {mn}, max: {mx}, avg:{avg}")

print("\n=== Problem 7 ===")
location = "Lagos, Nigeria, West Africa"
print("Uppercase:", location.upper())
parts = [p.strip() for p in location.split(",")]
print("Split parts:", parts)
print('Contains "Nigeria"?', "Nigeria" in location)
print("Replace region:", location.replace("West Africa", "Western Africa"))
print("count of 'a' (case_insensitive):", location.lower().count("a"))

print("\n=== Problem 8 ====")
filename = "cities.txt"
with open(filename, "w", encoding="utf-8") as f:
    f.write("Lagos,15000000\n")
    f.write("Abuja,3000000\n")
    f.write("Kano,4000000\n")

print(f"Contents of {filename}:")
try:
    with open(filename, "r", encoding="utf-8") as f:
        for line in f: print(line.strip())
except FileNotFoundError: print(f"Error: {filename} not found.")
try:
    total_pop = 0
    with open(filename, "r", encoding="utf-8")  as f:
        for line in f:
            name, pop = line.strip().split(",")
            total_pop += int(pop)      
    print("Total population from file:", total_pop)
except FileNotFoundError:
    print(f"Error: {filename} not found while computing total.")
except ValueError:
    print("Error: Invalid data in file.")

print("\n=== Problem 9===")
numbers = [1,2,3,4,5,6,7,8,9,10]
print("Squares:", [n*n for n in numbers])
print("Evens:", [n for n in numbers if n % 2 == 0])
print("Greater than 5:", [n for n in numbers if n>5])

print("\n=== Problem 10 ===")
try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Result of division:, a / b")
except ValueError:
    print("Error: Please enter valid numbers!")
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
finally:
    print("Calculation completed")