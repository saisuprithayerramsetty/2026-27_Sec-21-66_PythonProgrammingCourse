list_data = [1,2,3]
try:
    index = int(input("Enter index: "))
    value = list_data[index]
    print("Value:", value)
except ValueError:
    print("Please enter a valid interger index.")
except IndexError:
    print("Index is out of range")
