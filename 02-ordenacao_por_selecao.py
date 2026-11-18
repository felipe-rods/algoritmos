def search_low(arr):
    lowest_index = 0
    lowest_number = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < lowest_number:
            lowest_number = arr[i]
            lowest_index = i
    return lowest_index

def sort_selection(arr):
    new_arr = []
    for i in range(len(arr)):
        lowest = search_low(arr)
        new_arr.append(arr.pop(lowest))
    return new_arr

lista = [8, 2, 4, 1, 12, 10, 3, 6, 5, 9]
print(sort_selection(lista))
