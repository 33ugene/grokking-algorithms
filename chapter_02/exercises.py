"""
EXERCISE 2.1 - linked list
2.2 - linked list
2.3 - array
2.4 - new memory would needed to allocated for the new username,
      if theres no memory in sequence the list will need to be copied
      and move to another part of memory storage.
2.5 - faster
"""

def main():
    print(selectionSort([3, 4, 2, 2, 7, 8, 6]))


# def selectionSort(arr: []) -> list:
#     if not arr:
#         return []

#     newArr = []

#     for _ in range(len(arr)):
#         index = findBiggest(arr)
#         newArr.append(arr.pop(index))

#     return newArr


# def findBiggest(arr: []) -> int:
#     biggest = arr[0]
#     biggest_index = 0

#     for i in range(len(arr)):
#         if biggest < arr[i]:
#             biggest = arr[i]
#             biggest_index = i

#     return biggest_index


def selectionSort(arr: []) -> []:
    if not arr:
        return []

    for j in range(len(arr)):
        smallest = arr[j]
        small_index = j
        tmp = 0 

        for i in range(j, len(arr)):
            if smallest > arr[i]:
                smallest = arr[i]
                small_index = i
        
        tmp = arr[j]
        arr[j] = smallest
        arr[small_index] = tmp

    return arr
            



if __name__ == "__main__":
    main()