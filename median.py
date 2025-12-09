def sort(numbers):
    """
    Sort the numbers list in-place using bubble sort algorithm.
    Bubble sort repeatedly steps through the list, compares adjacent elements
    and swaps them if they are in the wrong order.
    """
    n = len(numbers)
    # Traverse through all array elements
    for i in range(n):
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Swap if the element found is greater than the next element
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]


def sortAndFindMedian(numbers):
    """
    Sort the numbers list and find the median value.
    For even-length lists, median is the average of two middle values.
    For odd-length lists, median is the middle value.
    """
    # Sort the numbers in ascending order
    sort(numbers)

    # Get the length of the sorted list
    n = len(numbers)

    # Check if the length is even
    if n % 2 == 0:
        # For even length, return average of two middle elements
        # Middle elements are at indices n//2 - 1 and n//2
        return (numbers[n // 2 - 1] + numbers[n // 2]) / 2
    else:
        # For odd length, return the middle element
        # Middle element is at index n//2
        return numbers[n // 2]


def run_predefined_tests():
    """
    Run the program with predefined test cases.
    """
    print("\n--- Running Predefined Test Cases ---\n")

    # Test case 1: Odd-length list
    test1 = [3, 1, 4, 2, 5]
    print(f"Input: {test1}")
    median1 = sortAndFindMedian(test1.copy())
    print(f"Median: {median1}")
    print()

    # Test case 2: Even-length list
    test2 = [10, 2, 8, 4]
    print(f"Input: {test2}")
    median2 = sortAndFindMedian(test2.copy())
    print(f"Median: {median2}")
    print()


def run_custom_input():
    """
    Prompt user to enter their own numbers and calculate the median.
    """
    print("\n--- Enter Your Own Numbers ---\n")

    while True:
        try:
            # Prompt user for comma-separated numbers
            user_input = input("Enter numbers separated by commas (e.g., 1, 2, 3.5, 4): ")

            # Split by comma and strip whitespace
            number_strings = user_input.split(',')

            # Convert to list of floats/integers
            numbers = []
            for num_str in number_strings:
                num_str = num_str.strip()
                # Try to convert to float (works for both int and float inputs)
                num = float(num_str)
                # If it's a whole number, convert to int for cleaner display
                if num.is_integer():
                    numbers.append(int(num))
                else:
                    numbers.append(num)

            # Check if we have at least one number
            if len(numbers) == 0:
                print("Error: Please enter at least one number.\n")
                continue

            # Display the input and calculate median
            print(f"\nInput: {numbers}")
            median = sortAndFindMedian(numbers.copy())
            print(f"Median: {median}\n")
            break

        except ValueError:
            print("Error: Invalid input. Please enter only numeric values separated by commas.\n")
        except Exception as e:
            print(f"Error: {e}\n")


def display_menu():
    """
    Display the main menu options.
    """
    print("=" * 40)
    print("  MEDIAN CALCULATOR")
    print("=" * 40)
    print("1. Use predefined test cases")
    print("2. Enter my own numbers")
    print("3. Exit")
    print("=" * 40)


def main():
    """
    Main function that displays menu and handles user choices.
    """
    while True:
        display_menu()

        # Get user choice
        choice = input("Enter your choice (1-3): ").strip()

        if choice == '1':
            # Run predefined test cases
            run_predefined_tests()
        elif choice == '2':
            # Run custom input mode
            run_custom_input()
        elif choice == '3':
            # Exit the program
            print("\nThank you for using the Median Calculator. Goodbye!\n")
            break
        else:
            # Invalid choice
            print("\nInvalid choice. Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
