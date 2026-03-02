def add(numbers):
    return sum(numbers)

def subtract(numbers):
    result = numbers[0]
    for n in numbers[1:]:
        result -= n
    return result

def multiply(numbers):
    result = 1
    for n in numbers:
        result *= n
    return result

def divide(numbers):
    result = numbers[0]
    for n in numbers[1:]:
        if n == 0:
            print("Error! Division by zero")
            return None
        result /= n
    return result


while True:
    print("1. Sum")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "5":
        print("Calculator closed")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice")
        continue

    nums = input("Enter numbers separated by space: ")

    try:
        numbers = list(map(float, nums.split()))
        if len(numbers) < 2:
            print("Enter at least 2 numbers!")
            continue
    except:
        print("Invalid input!")
        continue

    if choice == "1":
        result = add(numbers)
    elif choice == "2":
        result = subtract(numbers)
    elif choice == "3":
        result = multiply(numbers)
    elif choice == "4":
        result = divide(numbers)

    if result is not None:
        print("Result:", result)
