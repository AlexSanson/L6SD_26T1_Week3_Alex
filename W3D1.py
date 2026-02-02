"""Week 3 Day 1 exercises."""
"""Bubblesort

Research & Understand Bubble sort
Write Bubble sort algorithm
Test algorithm against set data
 

Insertion Sort

Research & understand Insertion Sort
Write Insertion Sort algorithm
Test algorithm against set data"""

import time

# Bubble sort algorithm
def bubble_sort(array, *, return_time: bool = True):
    t0 = time.perf_counter() if return_time else None
    n = len(array)
    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]
    if return_time:
        elapsed = time.perf_counter() - t0
        return array, round(elapsed, 6)
    return array, None

# Insertion sort algorithm
def insertion_sort(array, *, return_time: bool = True):
    t0 = time.perf_counter() if return_time else None
    for i in range(1, len(array)):
        cur = array[i]
        j = i - 1
        while j >= 0 and array[j] > cur:
            array[j + 1] = array[j]
            j -= 1
        array[j + 1] = cur
    if return_time:
        elapsed = time.perf_counter() - t0
        return array, round(elapsed, 6)
    return array, None

data1 = [765, 234, 512, 789, 321, 456, 876, 123, 678, 543,
890, 456, 234, 765, 321, 908, 567, 876, 345, 654,
432, 789, 123, 890, 567, 876, 345, 654, 321, 908,
765, 432, 789, 123, 890, 567, 876, 345, 654, 321,
908, 765, 432, 789, 123, 890, 567, 876, 345, 654]
data2 = [456, 234, 765, 321, 908, 567, 876, 345, 654, 432,
789, 123, 890, 567, 876, 345, 654, 321, 908, 765,
432, 789, 123, 890, 567, 876, 345, 654, 321, 908,
765, 432, 789, 123, 890, 567, 876, 345, 654, 321,
908, 765, 432, 789, 123, 890, 567, 876, 345, 654]
data3 = [654, 321, 908, 765, 432, 789, 123, 890, 567, 876,
345, 654, 321, 908, 765, 432, 789, 123, 890, 567,
876, 345, 654, 321, 908, 765, 432, 789, 123, 890,
567, 876, 345, 654, 321, 908, 765, 432, 789, 123,
890, 567, 876, 345, 654, 321, 908, 765, 432, 789]
data4 = [432, 765, 123, 908, 234, 567, 876, 345, 654, 321,
789, 876, 345, 654, 321, 908, 567, 876, 345, 654,
432, 789, 123, 890, 567, 876, 345, 654, 321, 908,
765, 432, 789, 123, 890, 567, 876, 345, 654, 321,
908, 765, 432, 789, 123, 890, 567, 876, 345, 654,
321, 908, 765, 432, 789, 123, 890, 567, 876, 345,
654, 321, 908, 765, 432, 789, 123, 890, 567, 876,
345, 654, 321, 908, 765, 432, 789, 123, 890, 567,
876, 345, 654, 321, 908, 765, 432, 789, 123, 890,
567, 876, 345, 654, 321, 908, 765, 432, 789, 123,
890, 567, 876, 345, 654, 321, 908, 765, 432, 789,
123, 890, 567, 876, 345, 654, 321, 908, 765, 432,
789, 123, 890, 567, 876, 345, 654, 321, 908, 765,
432, 789, 123, 890, 567, 876, 345, 654, 321, 908,
765, 432, 789, 123, 890, 567, 876, 345, 654, 321,
908, 765, 432, 789, 123, 890, 567, 876, 345, 654,
321, 908, 765, 432, 789, 123, 890, 567, 876, 345,
654, 321, 908, 765, 432, 789, 123, 890, 567, 876,
345, 654, 321, 908, 765, 432, 789, 123, 890, 567]
data5 = ["apple", "banana", "orange", "grape", "kiwi", "pineapple", "mango", "peach", "pear", "watermelon",
"strawberry", "blueberry", "raspberry", "blackberry", "lemon", "lime", "cherry", "plum", "apricot", "fig",
"grapefruit", "pomegranate", "avocado", "papaya", "coconut", "passionfruit", "guava", "lychee", "dragonfruit",
"persimmon", "raspberry", "blackberry", "strawberry", "cranberry", "blueberry", "elderberry", "gooseberry",
"boysenberry", "currant", "huckleberry", "blackcurrant", "lingonberry", "mulberry", "raspberry", "sloeberry",
"marionberry", "tayberry", "loganberry"]

print("Bubble Sort Tests:")

def show_timed(label, func, data):
    """Run `func` on a copy of `data`, print sorted result and elapsed seconds."""
    res, secs = func(data.copy(), return_time=True)
    print(f"{label}: Sorted data: {res}\n\nTook {secs * 1000:.6f}ms\n")

show_timed("Data set 1", bubble_sort, data1)
show_timed("Data set 2", bubble_sort, data2)
show_timed("Data set 3", bubble_sort, data3)
show_timed("Data set 4", bubble_sort, data4)
show_timed("Data set 5", bubble_sort, data5)

print("\nInsertion Sort Tests:")
show_timed("Data set 1", insertion_sort, data1)
show_timed("Data set 2", insertion_sort, data2)
show_timed("Data set 3", insertion_sort, data3)
show_timed("Data set 4", insertion_sort, data4)
show_timed("Data set 5", insertion_sort, data5)