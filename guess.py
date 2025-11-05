actual_num = 78
guessed_num = int(input("Guess a number: "))

while guessed_num != actual_num:
    if guessed_num < actual_num:
        print("Wrong \n Go higher")
        guessed_num = int(input("Guess another number: "))

    else:
        print("Wrong \n Go lower")
        guessed_num = int(input("Guess another number: "))

        
print(f"Correct, {guessed_num} is the actual num")
