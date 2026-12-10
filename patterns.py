# Question 2: Multiplication Tables using Nested Loops

print("===================================")
print("     MULTIPLICATION TABLES")
print("===================================")

# Outer loop for numbers 1 to 10
for i in range(1, 11):

    print("\nMultiplication Table of", i)
    print("-----------------------------------")

    # Inner loop for multiplication from 1 to 10
    for j in range(1, 11):

        result = i * j
        print(i, "x", j, "=", result)

    print("-----------------------------------")

print("\nAll multiplication tables completed!")