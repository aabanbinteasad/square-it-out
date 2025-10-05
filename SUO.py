# Program to create a list of squares between a given range
# and separate them into odd and even values

# Take input from the user
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

# Generate square values
squares = [num**2 for num in range(start, end + 1)]

# Separate odd and even squares
even_squares = [sq for sq in squares if sq % 2 == 0]
odd_squares = [sq for sq in squares if sq % 2 != 0]

# Print results
print("\nAll Squares:", squares)
print("Even Squares:", even_squares)
print("Odd Squares:", odd_squares)
