def find_maximum(arr: list[int]) -> int:
    """
    Find and return the maximum value in the array.
    Assume array is not empty.
    """
    # Your implementation here
    highest = arr[0]
    for num in arr:
        if num > highest:
            highest = num
    return highest

def count_even_numbers(arr: list[int]) -> int:
    """
    Count how many even numbers are in the array.
    """
    # Your implementation here
    count = 0
    for i in arr:
        if i % 2 == 0:
            count += 1
    return count
    
def sum_of_squares(arr: list[int]) -> int:
    """
    Calculate the sum of squares of all elements in the array.
    """
    # Your implementation here
    sum = 0
    for i in arr:
        sum += i**2 
    return sum

def reverse_array(arr: list[int]) -> list[int]:
    """
    Return a new array with elements in reverse order.
    """
    # Your implementation here
    rev = []
    for i in range(len(arr)):
        rev.append(arr[len(arr)-i-1])
    return rev



arr = [3, 1, 4, 1, 5, 9, 2, 6]
print(find_maximum(arr))      # 9
print(count_even_numbers(arr)) # 3
print(sum_of_squares(arr))    # 176
print(reverse_array(arr))     # [6, 2, 9, 5, 1, 4, 1, 3]