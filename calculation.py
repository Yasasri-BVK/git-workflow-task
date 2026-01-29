# simple_calculation.py
# This script is performing a simple addition of two numbers

def add_numbers(a, b):
    """
    This function is taking two numbers as input
    and returning their sum
    """
    return a + b


# This part is executing when the script is run directly
if __name__ == "__main__":
    num1 = 5
    num2 = 10

    # This is calling the function and storing the result
    result = add_numbers(num1, num2)

    # This is displaying the output
    print("The sum is:", result)