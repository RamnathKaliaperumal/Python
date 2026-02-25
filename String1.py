str="SIMPLEQUESTIONS"
print(str.count('E',2,12))

"""
We're counting how many times the letter E appears, but only from position 2 up to position 12. 
The string SIMPLEQUESTIONS has positions like this:
0:S, 1:I, 2:M, 3:P, 4:L, 5:E, 6:Q, 7:U, 8:E, 9:S, 10:T, 11:I, 12:O, and so on...
From position 2 to 12, we look at MPLEQUESTIO. 
The E's are at position 5 and position 8, so the count is 2.
"""