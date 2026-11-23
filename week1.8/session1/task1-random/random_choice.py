import random

# Read names from a file

with open("/workspaces/semester-1-jakesh/week1.8/session1/task1-random/names.txt") as infile:
    names = [ line.strip() for line in infile ]

# Ask user to enter a number, then randomly choose that many names
# from the list, avoiding any duplicate choices

# Display the chosen names, one per line

names_output = []

output_num = int(input("How many names to fetch?"))

while len(names_output) < output_num :
    random_index = random.randrange(0, len(names) - 1)
    if (names[random_index] in names_output) == False :
        names_output.append(names[random_index])

print(names_output)