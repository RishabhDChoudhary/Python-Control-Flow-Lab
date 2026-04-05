# Python Control Flow Lab - Final Version (No Menu)

# Exercise 0
def print_greeting():
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Exercise 1
def check_letter():
    letter = input("\nEnter a letter: ")

    if not letter.isalpha() or len(letter) != 1:
        print("Invalid input. Please enter a single alphabet letter.")
        return

    if letter.lower() in "aeiou":
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

# Exercise 2
def check_voting_eligibility():
    try:
        age = int(input("\nPlease enter your age: "))
        if age < 0:
            print("Age cannot be negative.")
        elif age >= 18:
            print("You are eligible to vote.")
        else:
            print("You are not eligible to vote.")
    except:
        print("Invalid input. Please enter a number.")

# Exercise 3
def calculate_dog_years():
    try:
        age = int(input("\nInput a dog's age: "))
        if age < 0:
            print("Age cannot be negative.")
            return

        if age <= 2:
            dog_years = age * 10
        else:
            dog_years = 20 + (age - 2) * 7

        print(f"The dog's age in dog years is {dog_years}.")
    except:
        print("Invalid input.")

# Exercise 4
def weather_advice():
    cold = input("\nIs it cold? (yes/no): ").lower()
    raining = input("Is it raining? (yes/no): ").lower()

    if cold == "yes" and raining == "yes":
        print("Wear a waterproof coat.")
    elif cold == "yes" and raining == "no":
        print("Wear a warm coat.")
    elif cold == "no" and raining == "yes":
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")

# Exercise 5
def determine_season():
    month = input("\nEnter the month (Jan - Dec): ").title()
    day = int(input("Enter the day: "))

    if (month == "Dec" and day >= 21) or month in ["Jan", "Feb"] or (month == "Mar" and day <= 19):
        season = "Winter"
    elif (month == "Mar" and day >= 20) or month in ["Apr", "May"] or (month == "Jun" and day <= 20):
        season = "Spring"
    elif (month == "Jun" and day >= 21) or month in ["Jul", "Aug"] or (month == "Sep" and day <= 21):
        season = "Summer"
    elif (month == "Sep" and day >= 22) or month in ["Oct", "Nov"] or (month == "Dec" and day <= 20):
        season = "Fall"
    else:
        print("Invalid date.")
        return

    print(f"{month} {day} is in {season}.")

# ---------------- RUN ALL EXERCISES ----------------

print("\n--- Running All Exercises ---")

print_greeting()
check_letter()
check_voting_eligibility()
calculate_dog_years()
weather_advice()
determine_season()