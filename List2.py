L1=[1,2,3]
L2=L1
L1.append(7)
L2.insert(2,14)
L1.remove(1)
print(L1)

"""
This is about nicknames. 
L2=L1 doesn't make a copy of the list; it just gives the same list a second nickname, L2. 
Anything you do to L1 or L2 happens to the one and only list.

    L1 = [1, 2, 3]

    L2 now points to the same list.

    L1.append(7) adds 7 to the end. The list is now [1, 2, 3, 7].

    L2.insert(2, 14) puts 14 in position 2. The list is now [1, 2, 14, 3, 7].

    L1.remove(1) removes the number 1 from the list. The final list is [2, 14, 3, 7].

    print(L1) shows this list.
"""