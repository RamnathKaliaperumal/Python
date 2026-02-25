str='Fun@Python3.0'
m = ""
for i in range(0, len(str)):
    if str[i].isupper():
        m = m + str[i].lower()
    elif str[i].islower():
        m = m + str[i].upper()
    else:
        if i % 2 == 0:
            m = m + str[i-1]
        else:
            m = m + "#"

print(m)

"""
Let's go through each character:
i	Character	    Type	    Action	            Result so far
0	'F'	        Uppercase	→ lowercase 'f'	        "f"
1	'u'	        Lowercase	→ uppercase 'U'     	"fU"
2	'n'	        Lowercase	→ uppercase 'N'	        "fUN"
3	'@'	        Not letter	i=3 (odd) → add '#' 	"fUN#"
4	'P'	        Uppercase	→ lowercase 'p'	        "fUN#p"
5	'y'	        Lowercase	→ uppercase 'Y'	        "fUN#pY"
6	't'	        Lowercase	→ uppercase 'T'	        "fUN#pYT"
7	'h'	        Lowercase	→ uppercase 'H'	        "fUN#pYTH"
8	'o'	        Lowercase	→ uppercase 'O'	        "fUN#pYTHO"
9	'n'     	Lowercase	→ uppercase 'N'	        "fUN#pYTHON"
10	'3'	        Digit	    i=10 (even) → add char at i-1 ('n')	"fUN#pYTHONn"
11	'.'	        Not letter	i=11 (odd) → add '#'	"fUN#pYTHONn#"
12	'0'	        Digit	    i=12 (even) → add char at i-1 ('.')	"fUN#pYTHONn#."
"""