# calculation 
a = 245
b = 54 
c = 12
d = 24
# text colors
RED = "\033[31m"
BLUE = "\033[34m"
GREEN = "\033[32m"
YELLOW ="\033[33m"

# text styles
BOLD ="\033[1m"
UNDERLINE ="\033[4m"
RESET ="\033[0m"

# BACKGROUND
RED ="\033[41m"
GREEN ="\033[42m"
PURPLE ="\033[45m"


print("a:",245)
print("b:",54)
print("c:",12)
print("d:",24)

# ADDITION
addition = a + b 
print(YELLOW +"\n1 . ADDITION" + RESET)
print(GREEN +"245 + 54 =" + RESET,addition)
print("\033[45m")


# SUBTRACTION
subtraction = d - c
print(BLUE +"\n2 . SUBTRACTION" + BOLD)
print("24 - 12 =",subtraction)