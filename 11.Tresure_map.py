#This Python program simulates a simple treasure map game. 
# The map is represented as a 3x3 grid where each cell is initially empty. 
# The user provides a two-digit input — the first digit indicates the column (horizontal position) and the second digit indicates the row (vertical position). 
# Based on this input, the program places an “X” on the map to mark the chosen spot for the treasure.

row1 = [" ", " ", " "," ", " ", " ", " ", " "]
row2 = [" ", " ", " "," ", " ", " ", " ", " "]
row3 = [" ", " ", " "," ", " ", " ", " ", " "]

map_ = [row1, row2, row3]   # renamed to avoid overwriting Python's map function
print(f"{row1}\n{row2}\n{row3}")

position = input("Where do you want to put the treasure? ")

horizontal = int(position[0])   # column
vertical = int(position[1])     # row

selected_row = map_[vertical - 1]
selected_row[horizontal - 1] = "X"

print(f"{row1}\n{row2}\n{row3}")
