students_heights = input("Input a list of students heights: ").split()
for n in range(0, len(students_heights)):
    students_heights[n] = int(students_heights[n])

total_height = 0
number_of_students = 0

for height in students_heights:
    total_height += height
    number_of_students += 1

average_height = round(total_height / number_of_students)
print(f"average height  = ", average_height )
