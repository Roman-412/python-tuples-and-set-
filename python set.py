# Part 1: Basic Set Operations
rainfall_data = {120, 150, 180, 120, 90, 110, 130}
# 1.
print("Number of values:", len(rainfall_data))
# 2.
# rainfall_data[0] = 200  # This will give Error
# 3
print(150 in rainfall_data)
# 4
rainfall_list = list(rainfall_data)
print(rainfall_list)
# 5
for value in rainfall_data:
    print(value)
# 6
rainfall_data.remove(120)
print(rainfall_data)
# 7
rainfall_data.add(110)
print(rainfall_data)

# Part 2: Joining Multiple Sets
rainfall_chennai = {120, 140, 160, 180}
rainfall_madurai = {110, 130, 150, 180}
rainfall_coimbatore = {100, 120, 180, 200}
# 1.
unique_chennai_madurai = rainfall_chennai | rainfall_madurai  # union operator
print(unique_chennai_madurai)
# 2.
all_rainfall = rainfall_chennai.copy()
all_rainfall.update(rainfall_madurai)
all_rainfall.update(rainfall_coimbatore)
print("Merged set using update():", all_rainfall)
# 3
common_rainfall = rainfall_chennai & rainfall_madurai & rainfall_coimbatore
print("Common rainfall:", common_rainfall)
# 4
unique_chennai = rainfall_chennai - (rainfall_madurai | rainfall_coimbatore)
print("Unique Chennai rainfall:", unique_chennai)
# 5
at_least_two = (rainfall_chennai & rainfall_madurai) | (rainfall_chennai & rainfall_coimbatore) | (rainfall_madurai & rainfall_coimbatore)
print("Rainfall in at least two cities:", at_least_two)
# 6
increased_rainfall = {x + 10 for x in rainfall_chennai}  
print("Increased rainfall by 10:", increased_rainfall)
# Part 3: Miscellaneous Methods
# 1
del rainfall_coimbatore
# 2
rainfall_chennai.clear()
print(rainfall_chennai)