import operator
import random
import sys

amount_of_questions = 5

min = 1
max = 9

available_operations = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}

def main():
    while True:
        print("Available operations: (+), (-), (*), (/).")

        operation = input("What operation do you like to do? \n type 'exit' to leave: ")

        if operation == "exit":
            sys.exit()

        if operation in available_operations:
            break

    calculate(operation)


def calculate(operation):
    for i in range(1, amount_of_questions + 1):

        while True:
            first_element = random.randint(min, max)
            second_element = random.randint(min, max)

            expected_result = available_operations[operation](first_element, second_element)

            result_type = type(expected_result)
            is_int = False

            if result_type == float:
               is_int = int(str(expected_result).split('.')[1]) == 0

            if expected_result > 0 and is_int:
                break

        print(f"{first_element} {operation} {second_element}")
        print(f"Attempt {i}")

        while True:
            answer = int(input("What is the answer? "))
            if answer == expected_result:
                break

    main()

if __name__ == "__main__":
    main()