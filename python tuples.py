# Activity 1: Tuples Basics
fruits = ("apple", "banana", "cherry", "mango", "banana")
# 1.
length = len(fruits)
print("Length of tuple:", length)
# 2.
index_banana = fruits.index("banana")
print("Index of first 'banana':", index_banana)
# 3.
# fruits[2] = "grape"  # TypeError: 'tuple' object does not support item assignment
# 4.
fruits_list = list(fruits)
fruits_list[2] = "grape"
fruits = tuple(fruits_list)
print("Modified tuple:", fruits) 

# Activity 2: Tuples Grouping
colors = ("red", "green", "blue")
shapes = ("circle", "square", "triangle")
# 1.
sum = colors + shapes
print("Combined tuple:", sum)
# 2.
color = colors * 3
print("Repeated colors:", color)
# 3.
art_list = list(sum)      
art_list.append("Diamond") 
sum = tuple(art_list)     
print("Art tuple after adding Diamond:", sum)
# 4.
middle_index = len(sum) // 2
middle_element = sum[middle_index]
print("Middle element of art tuple:", middle_element)
# 5.
exists = "square" in sum
print("'square' exists in art tuple:", exists)
# Activity 3: Tuple Operations
marks = (78, 85, 69, 90, 85)
# 1.
highest = max(marks)
lowest = min(marks)

print("Highest mark:", highest)  # Output: 90
print("Lowest mark:", lowest) 
# 2.
count_85 = marks.count(85)
print("Occurrences of 85:", count_85)
# 3.
average = sum(marks) / len(marks)
print("Average marks:", average) 
# Activity 4: Rainfall Data:
monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)
# 1.
total_rainfall = sum(monthly_rainfall)
print("Total annual rainfall:", total_rainfall)
# 2.
average_rainfall = sum(monthly_rainfall) / len(monthly_rainfall)
print("Average monthly rainfall:", average_rainfall)
# 3.
months_with_120 = [i+1 for i, rainfall in enumerate(monthly_rainfall) if rainfall == 120]
print("Months with 120 mm rainfall:", months_with_120) 
# 4
highest = max(monthly_rainfall)
lowest = min(monthly_rainfall)

print("Highest rainfall:", highest)  # Output: 180
print("Lowest rainfall:", lowest) 
