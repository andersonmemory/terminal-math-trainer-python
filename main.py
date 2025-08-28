import operator
import random

operation = "+"
amount_of_questions = 5

min = 1
max = 9

available_operations = {"+": operator.add, "-": operator.sub}

def main():
    while True:
        print("Available operations: (+), (-).")

        operation = input("What operation do you like to do?")

        if operation in available_operations:
            break

    calculate(operation)


def calculate(operation):
    if operation == "+":
        for i in range(1, amount_of_questions + 1):
            first_element = random.randint(min, max)
            second_element = random.randint(min, max)

            expected_result = available_operations[operation](first_element, second_element)

            print(f"{first_element} + {second_element}")
            print(f"Attempt {i}")

            while True:
                answer = int(input("What is the answer? "))
                if answer == expected_result:
                    break


if __name__ == "__main__":
    main()