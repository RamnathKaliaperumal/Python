var = "HELLO_PYTHON"  
print(var[3:8] + var[-9:-4])

# Define a string variable
# Print a substring made from:
# - characters at positions 3 to 7 ("LO_PY")
# - plus characters from -9 to -5 from the end ("LO_PY")

"""
why does it not consider 3 to 8 ?

In Python slices, the start index is inclusive and the end index is exclusive.
So for var = "HELLO_PYTHON":

Index positions (positive):
H(0) E(1) L(2) L(3) O(4) _(5) P(6) Y(7) T(8) H(9) O(10) N(11)

Index positions (negative):
H(-12) E(-11) L(-10) L(-9) O(-8) _(-7) P(-6) Y(-5) T(-4) H(-3) O(-2) N(-1)

var[3:8] takes indices 3,4,5,6,7 → "LO_PY"
It stops before index 8, so 8 is not included.
Same rule for negative indices: var[-9:-4] takes positions -9 to -5, stopping before -4.
In this case, you again get the same substring "LO_PY".
"""