car = {"brand":"Ford","model":"Mustang","year":1964}
print(list(car.values()))
car.popitem()
print(list(car.values()))
print(car)

"""
(I) Write a statement to display all the values in a list format.
Answer: print(list(car.values()))
Output: ["Ford", "Mustang", 1964]

values() gets all the dictionary values, and list() turns them into a list

(II) Write a statement to remove the last item from car
Answer: car.popitem()

popitem() removes the last key-value pair added

Note:
The pop() function removes the key-value pair of the key passed 
whereas the popitem() function removes the last key-value pair from the dictionary.
"""