import random
import time # Might need this?

array_size : int = 1000000
array : list = [i+1 for i in range(array_size)]
#print(array) 

chosen_number : int = random.randint(1,array_size)
attempts : int = 0
geuss : None | int = None

while geuss != chosen_number:
    attempts +=1
    middle = len(array)//2
    geuss = array[middle]
    if geuss > chosen_number:
        array = array[:middle]
    elif geuss < chosen_number:
        array = array[middle:]
    else:
        break

print(f" The computer got {chosen_number} in {attempts} tries!")
