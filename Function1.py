def foo(s1,s2):
    l1=[ ] 
    l2=[ ] 
    for x in s1:
        l1.append(x)
    for x in s2:
        l2.append(x)
    return l1,l2

a,b=foo("FUN","DAY")
print(a,b)

"""
Explanation:
- Define a function foo(s1, s2) that:
    - creates two empty lists l1 and l2
    - loops over each character x in the first string s1 and appends it to l1
    - loops over each character x in the second string s2 and appends it to l2
    - returns the two lists (l1, l2)
- Call foo("FUN", "DAY") and unpack the returned lists into a and b:
    - a becomes ['F', 'U', 'N']
    - b becomes ['D', 'A', 'Y']
- Print a and b, so the output is: ['F', 'U', 'N'] ['D', 'A', 'Y'].
"""