lst1 = [10, 15, 20, 25, 30]
lst1.insert(3, 4)
lst1.insert(2, 3)
print(lst1[-5])

"""
lst1 = [10, 15, 20, 25, 30]
lst1.insert(3, 4) means "put the number 4 in position 3". The list becomes [10, 15, 20, 4, 25, 30].
lst1.insert(2, 3) means "put the number 3 in position 2". The list becomes [10, 15, 3, 20, 4, 25, 30].
lst1[-5] means "count 5 steps from the end" in this list -> [10, 15, 3, 20, 4, 25, 30].
    Index -1: 30
    Index -2: 25
    Index -3: 4
    Index -4: 20
    Index -5: 3
"""