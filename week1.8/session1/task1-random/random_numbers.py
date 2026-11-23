import random

# Get user to input how many random numbers they want

# Generate this many random numbers

# Write the random numbers to a file named random.txt, one number per line

random_num_length = int(input("Enter file length"))

open("/workspaces/semester-1-jakesh/week1.8/session1/task1-random/random.txt", "w").close()

with open("/workspaces/semester-1-jakesh/week1.8/session1/task1-random/random.txt", "a") as my_file :
    for x in range (0, random_num_length) :
        random_num = random.randint(0, 100000)

        my_file.write(str(random_num) + "\n")

my_file.close()