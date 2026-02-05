def linearSearch(lst, key):
    for i in range(len(lst)):
        if lst[i] == key:
            return i
    return "not found"

print(linearSearch([1,67,23,99,32,88,4], 32))