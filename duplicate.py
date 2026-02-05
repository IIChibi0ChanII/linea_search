def duplicateElement(arr):
    if not arr:
        return []
    set_ = set()
    duplicates = set()
    for i in range(len(arr)):
        if arr[i] in set_:
            duplicates.add(arr[i])
        else:
            set_.add(arr[i])
    return list(duplicates)
            

arr = [1,64,32,67,23,9,8,32,1]
print(duplicateElement(arr))