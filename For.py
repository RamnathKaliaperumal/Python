import random
PICKER = random.randint(0,3)
COLORS = ["BLUE", "PINK", "GREEN", "RED"]
print(PICKER)
for I in COLORS:
    for J in range(1, PICKER):
        print(I, end="")
    print()

"""
What possible output(s) are expected to be displayed? 
Also specify the minimum and maximum value for PICKER.

Minimum value of PICKER: 0
Maximum value of PICKER: 3

"""