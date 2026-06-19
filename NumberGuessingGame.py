import random

print("This is a number guessing game")
print("There is 4 levels which you have a choice on which one you wanna do")

while True:
    print("1. 1-5", "2. 1-10", "3. 1-25", "4. 1-50", "5. custom")
    try:
        level_choice = int(input(""))
    except ValueError:
        print("It has to be a number!")
        continue

# Functions-----------------------------------------------------------------------
    def answer_guessed(level):
        print("Good job you guessed the number:", level)

    def number_guessed_func(between):
        print("pick your number that you wanna guess between: ", between)

    guess_counter = 1

    def not_a_number():
        try:
            number_guessed = int(input(""))
            return number_guessed
        except ValueError:
            print("It has to be a number!")
            return None

    def number_guessed_None(number_guessed):
        return number_guessed is None
    
    def process_quit():
        print(f"You guessed the number in {guess_counter} guesses")
        print("Thanks for playing my game")

        while True:
            try_again_option = input("Do you wanna try again?: ")
            if try_again_option.lower() == "yes":
                break
            elif try_again_option.lower() == "no":
                exit()
            else:
                print("It has to be either yes or no")

    def process(range, level):
        number_guessed_func(range)
        number_guessed = not_a_number()

        if number_guessed_None(number_guessed):
            return None
        global guess_counter
        if number_guessed == level:
            print("Good job you guessed the number:", level)
            process_quit()
        elif number_guessed > level:
            print("The number is smaller")
            guess_counter += 1
        elif number_guessed < level:
            print("The number is bigger")
            guess_counter += 1
        else:
            print("error")

    # Level choices--------------------------------------------------------------------
    if level_choice == 1:
        level1 = random.randint(1, 5)
    elif level_choice == 2:
        level2 = random.randint(1, 10)
    elif level_choice == 3:
        level3 = random.randint(1, 25)
    elif level_choice == 4:
        level4 = random.randint(1, 50)

    while True:
        if level_choice == 1 and process("1, 5", level1) is None:
            process("1, 5", level1)
        elif level_choice == 2 and process("1, 10", level2) is None:
            process("1, 10", level2)
        elif level_choice == 3 and process("1, 25", level3) is None:
            process("1, 25", level3)
        elif level_choice == 4 and process("1, 50", level4) is None:
            process("1, 50", level4)
        elif level_choice == 5:
            try:
                custom_first_number = int(input("pick your first number: "))
            except ValueError:
                print("It has to be a number!")
                continue

            try:
                custom_secound_number = int(input("pick you secound number: "))
            except ValueError:
                print("It has to be a number!")
                continue

            if custom_first_number > custom_secound_number:
                print("First number has to be smaller than secound!")
                continue

            custom_level = random.randint(custom_first_number, custom_secound_number)

            while True:
                print(f"Pick a number between {custom_first_number} and {custom_secound_number}")
                number_guessed = not_a_number()

                if number_guessed_None(number_guessed):
                    continue

                if number_guessed == custom_level:
                    print("Good job you guessed the number:", custom_level)
                    break
                elif number_guessed > custom_level:
                    print("The number is smaller")
                    guess_counter += 1
                elif number_guessed < custom_level:
                    print("The number is bigger")
                    guess_counter += 1
            break

        elif level_choice >= 6 or level_choice <= 0:
            try:
                level_choice = int(input("pick a number only from given available choices: "))
            except ValueError:
                print("It has to be a number!")