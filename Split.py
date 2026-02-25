s = "mail2ict@ictsangathan.ict.in"
s = s.split("ict")
print(s)
op = s[0] + "@ict" + s[2]
print(op)

"""
Explanation:
- Start with the string: "mail2ict@ictsangathan.ict.in"
- Call s.split("ict"), which splits the string everywhere "ict" appears.
  This returns a list of pieces around "ict".
- Print the list so we can see the split result -> ['mail2', '@', 'sangathan.', '.in']
- Rebuild a string with:
    - s[0]  : mail2
    - "@ict": add the text "@ict"
    - s[2]  : sangathan.
- Print the final reconstructed string stored in op.
"""