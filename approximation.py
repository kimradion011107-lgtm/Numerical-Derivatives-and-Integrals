import math
print("Choose type of function:")
print("Sine = 1")
print("Cosine = 2")
print("Exponential = 3")
function_type_number = int(input())
match function_type_number:
    case 1:
        function_type = math.sin
    case 2:
        function_type = math.cos
    case 3:
        function_type = math.exp
    case _:
        print("Incorrect input")
        exit()
print("Enter h value")
h = float(input())
x_values = [x / 100 for x in range(-1000, 1001)]
for i in x_values:
    dx = h
    dy = function_type(i+h)-function_type(i)
    derivative_at_x = dy/dx
    print("at x = " + str(i) + "derivative is " + str(derivative_at_x))