# Question 3: User Defined Module
# Contains factorial, prime checking and reverse number functions

def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"

    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def reverse_number(n):
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10

    return reverse


# Testing the module functions
if __name__ == "__main__":
    print("Testing mymath module")

    print("Factorial of 5:", factorial(5))
    print("Is 7 prime?:", is_prime(7))
    print("Reverse of 1234:", reverse_number(1234))