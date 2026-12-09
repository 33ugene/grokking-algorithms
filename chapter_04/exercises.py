import random

def main():
    print(sum([1,2,3,4,5,6,7]))
    print(count([1,2,3,4,5,6,7]))
    print(find_max([1,2,8,4,5,6,7]))
    print(my_max([1,2,8,4,5,6,7]))
    print(qSort([8, 3, 5, 1, 9, 2]))
    print(qSort([5, 5, 5, 5]))
    print(qSort([1, 2, 3, 4, 5]))
    print(qSort([]))

    print(randomPivot([8, 3, 5, 9,1, 9, 2]))


# Exercise 4.1
def sum(arr:[int]) -> int:
    if not arr:
        return 0
    else:
        return arr[0] + sum(arr[1:])

# Exercise 4.2
def count(arr:[int]) -> int:
    if not arr:
        return 0
    else:
        return 1 + count(arr[1:])

# Exercise 4.3 my answer
def find_max(arr, index=0):
    if not arr:
        return None
    
    if index == len(arr) - 1:
        return arr[index]
    
    return max(arr[index], find_max(arr, index + 1))


# Book answer
def my_max(arr):
    if len(arr) == 2:
        return arr[0] if arr[0] > arr[1] else arr[1]
    
    submax = my_max(arr[1:])

    return arr[0] if arr[0] > submax else submax


# Exercise 4.4
# Base case for binary search
# base case: an array with one number if that number = target return target's index if not number in not in the list
# recursive case: if mid not == number find mid > or < and throw away the other half

# Exercise 4.5 - O(n)
# Exercise 4.6 - O(n)
# Exercise 4.7 - O(1)
# Exercise 4.8 - O(n^2)

def qSort(arr: list[int]):
    if len(arr) < 2:
        return arr
    
    pivot = arr[0]
    smaller = []
    larger = []

    for i in arr[1:]:
        if i > pivot:
            larger.append(i)
        if i <= pivot:
            smaller.append(i)
    
    return qSort(smaller) + [pivot] + qSort(larger)


def randomPivot(arr: list[int]):
    if len(arr) < 2:
        return arr

    pivot_index = random.randrange(len(arr))
    pivot = arr[pivot_index]

    smaller = []
    larger = []

    for index, value in enumerate(arr):
        if value == pivot and index == pivot_index:
            continue
        if value > pivot:
            larger.append(value)
        if value <= pivot:
            smaller.append(value)
    
    return randomPivot(smaller) + [pivot] + randomPivot(larger)

if __name__ == "__main__":
    main()