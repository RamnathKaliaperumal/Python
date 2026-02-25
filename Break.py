for name in ["john", "Garima", "Seema", "Kiran"]:
    print(name)
    if name[0]=='S':
        break
else:
    print("completed")

print("Well Done")

"""
First name "john" → prints, first letter not 'S' → continue

Second name "Garima" → prints, first letter not 'S' → continue

Third name "Seema" → prints, first letter IS 'S' → BREAK stops the loop immediately

The else: part only runs if loop completes without breaking, so it's skipped

Finally prints "Well Done"
"""