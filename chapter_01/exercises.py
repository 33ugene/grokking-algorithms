""""
EXERCISE 1.1 - log 128 == 7
EXERCiSE 1.2 - log 256 == 8
EXERCISE 1.3 - binary search = O(log n) 
EXERCISE 1.4 - linear search = O(n)
EXERCISE 1.5 - O(n)
EXERCISE 1.6 - O(1) ! O(n) 
"""

def main():
    some_list = [1, 3, 5, 7, 9, 11, 13, 15, 17]

    print(binarySearch(some_list, 13))

def binarySearch(arr: [int], item: int) -> int | None:
    if not arr:
        return None

    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        target = arr[mid]

        if target == item:
            return mid
        if target <= item:
            low = mid + 1
        else:
            high = mid - 1
        
    return None
        

if __name__ == "__main__":
    main()