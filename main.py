import random

operation = "+"
amount_of_questions = 5

min = 1
max = 9


if operation == "+":
    for i in range(1, amount_of_questions + 1):
        first_parcel = random.randint(min, max)
        second_parcel = random.randint(min, max)

        expected_result = first_parcel + second_parcel

        print(f"{first_parcel} + {second_parcel}")
        print(f"Attempt {i}")

        while True:
            answer = int(input("What is the answer? "))
            if answer == expected_result:
                break
    