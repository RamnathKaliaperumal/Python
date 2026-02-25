Text = 'Happy hour12-3'
L = ""
for i in range(len(Text)):
    if Text[i].isupper():
        L = L + Text[i].lower()
    elif Text[i].islower():
        L = L + Text[i].upper()
    elif Text[i].isdigit():
        L = L + (Text[i]*2)
    else:
        L = L + '#'

print(L)

"""
i	Char	    Type	Action	        Result
0	'H'	        Upper	→ 'h'	        "h"
1	'a'	        Lower	→ 'A'	        "hA"
2	'p'	        Lower	→ 'P'	        "hAP"
3	'p'	        Lower	→ 'P'	        "hAPP"
4	'y'	        Lower	→ 'Y'	        "hAPPY"
5	' '	        Space	→ add '#'	    "hAPPY#"
6	'h'         Lower	→ 'H'	        "hAPPY#H"
7	'o'	        Lower	→ 'O'	        "hAPPY#HO"
8	'u'	        Lower	→ 'U'	        "hAPPY#HOU"
9	'r'	        Lower	→ 'R'	        "hAPPY#HOUR"
10	'1'	        Digit	→ '1'×2 = '11'	"hAPPY#HOUR11"
11	'2'	        Digit	→ '2'×2 = '22'	"hAPPY#HOUR1122"
12	'-'	        Other	→ add '#'	    "hAPPY#HOUR1122#"
13	'3'	        Digit	→ '3'×2 = '33'	"hAPPY#HOUR1122#33"
"""