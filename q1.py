def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    if not isinstance(x, (int, float)) or isinstance(x, bool) \
            or not isinstance(y, (int, float)) or isinstance(y, bool):
        return -1
    x, y = y, x
    print("x =", x, ", y =", y)
    return x, y


# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
print(swap("Apple", 10))
print(swap(9, 17))

#test result:
# -1
# x = 17 , y = 9
# (17, 9)
