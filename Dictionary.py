my_dict={"Name":"Aman","Age":26} # Statement 1
print(my_dict.setdefault("phones","9789786546")) #Statement 2

"""
What does Statement 2 do?

The setdefault method is like a helpful elf. 
You tell it, "Look for a key called phones. If it's not there, set its value to 9789786546 and show it to me." 
Since phones wasn't in the dictionary, the elf adds it to the end. The dictionary now has Name, Age, and then phones.
"""