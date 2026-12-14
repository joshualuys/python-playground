import time
import random

def bubble_sort(arr: list[int]) -> list[int]:
    """
    Sort array using bubble sort algorithm.
    Return a new sorted list.
    """
    # Your implementation here NOOOOOO
    pass

def selection_sort(arr: list[int]) -> list[int]:
    """
    Sort array using selection sort algorithm.
    Return a new sorted list.
    """
    # Your implementation here
    pass

def insertion_sort(arr: list[int]) -> list[int]:
    """
    Sort array using insertion sort algorithm.
    Return a new sorted list.
    """
    # Your implementation here
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and arr[j]>current:
            arr[j+1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr

def merge_sort(arr: list[int]) -> list[int]:
    """
    Sort array using merge sort algorithm.
    Return a new sorted list.
    """
    # Your implementation here
    if len(arr) <= 1:
        return arr

    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j+= 1

    return result

def time_sort_algorithm(sort_func, arr: list[int]) -> float:
    """
    Time how long it takes to sort the array using the given function.
    Return execution time in milliseconds.
    """
    # Your implementation here
    pass

def compare_algorithms(sizes: list[int]) -> dict:
    """
    Compare sorting algorithms on arrays of different sizes.
    Return timing results for each algorithm and size.
    """
    # Your implementation here
    pass
#Test functionality:

# Test with small array 
test_arr = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(test_arr))    # [11, 12, 22, 25, 34, 64, 90]
print(merge_sort(test_arr))     # [11, 12, 22, 25, 34, 64, 90]
print(insertion_sort(test_arr)) # [11, 12, 22, 25, 34, 64, 90]

# Compare performance
results = compare_algorithms([100, 500, 1000])
print(results)