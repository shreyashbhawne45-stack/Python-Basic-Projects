# Simple lambda function to square a number
square_func = lambda x: x * x

# Generate numbers 1 to 20
squares_list = []
for i in range(1, 21):
    result = square_func(i)
    squares_list.append(result)

print("All squares from 1 to 20:", squares_list)

# Find and print only the even squares
print("Even squares:")
for sq in squares_list:
    if sq % 2 == 0:
        print(sq, end=" ")
print() # clear line