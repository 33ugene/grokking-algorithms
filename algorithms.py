def main():
    # list1 = [1, 3, 5, 7, 9, 11]
    # list2 = [2, 4, 6, 8, 10, 12, 14]
    # list3 = [3, 8, 12, 17, 21, 25, 30, 34, 39, 42, 47, 51, 56, 60]
    # list4 = [-20, -15, -10, -5, 0, 5, 10, 15]
    # list5 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # list6 = [7]
    # list7 = []
    # list8 = [-50, -12, 0, 4, 19, 27, 33, 48, 72, 100, 150, 300]

    list1 = [9, 3, 7, 1, 5]
    list2 = [14, 2, 19, 6, 11, 4]
    list3 = [30, 8, 42, 17, 3, 25, 12, 39]
    list4 = [-5, 10, -20, 0, 15, -10]
    list5 = [8, 8, 3, 1, 5, 3, 9]
    list6 = [100, 2, 75, 14, 33, 1, 56, 20]
    list7 = [7]
    list8 = []
    list9 = [50, -3, 12, 0, 99, -20, 4, 18, 1, 65]
    list10 = [5, 4, 3, 2, 1]

    # print(binarySearch(list1, 7))   # 3
    # print(binarySearch(list1, 4))   # -1
    # print(binarySearch(list2, 14))  # 6
    # print(binarySearch(list3, 30))  # 6
    # print(binarySearch(list4, -15)) # 1
    # print(binarySearch(list5, 11))  # -1
    # print(binarySearch(list6, 7))   # 0
    # print(binarySearch(list7, 5))   # -1
    # print(binarySearch(list8, 19))  # 4

    print(selectionSort(list1))
    print(selectionSort(list1))
    print(selectionSort(list2))
    print(selectionSort(list3))
    print(selectionSort(list4))
    print(selectionSort(list5))
    print(selectionSort(list6))
    print(selectionSort(list7))
    print(selectionSort(list8))




def binarySearch(arr:list[int], target) -> int:
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        search = arr[mid]

        if search == target:
            return mid
        if search < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def selectionSort(arr:[int]) -> []:
    if not arr:
        return []

    newArr = []

    for _ in range(len(arr)):
        index = findSmallest(arr)
        newArr.append(arr.pop(index))

    return newArr
        

def findSmallest(arr:[int]) -> int:
    smallest = arr[0]
    smallest_index = 0

    for i in range(len(arr)):
        if smallest > arr[i]:
            smallest = arr[i]
            smallest_index = i

    return smallest_index



if __name__ == "__main__":
    main()
