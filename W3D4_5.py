"""Week 3 Day 4 & 5 exercises."""
"""
The number of young Kiwis playing Rugby Union is steadily increasing, 
and is becoming more difficult to keep track of the full details of each player that plays for a club in Auckland. 
The NZRU (New Zealand Rugby Union) have a list of promising young players to keep an eye out to scout for the grassroot, 
city and national teams. With an increase in demand for some of these players, 
NZRU have managed to make a list of each of these players with this data:

Age
Height
Gender
The NZRU need a way to sort the player list by age eligibility to play for the All Blacks national team. 
You must use each of the sorting algorithms against the dataset provided to record and find which algorithm sorts the list out the fastest. 
Record the time for each of the sorting algorithms in an excel file and find which algorithm sorts the data the fastest. 
Note you must show evidence as to which algorithm runs the fastest.
"""
import pandas as pd
import time
import os

xlsx_path = os.path.join(os.path.dirname(__file__), "rugby_players_data-1.xlsx")
nzru = pd.read_excel(xlsx_path)
print(f"Initial preview — showing first 10 rows (of {len(nzru)})")
print(nzru.head(10))

# Selection sort algorithm
def selection_sort(array, *, return_time: bool = True):
    t0 = time.perf_counter() if return_time else None
    n = len(array)
    for i in range(n):
        min = i
        for j in range(i + 1, n):
            if array[j] < array[min]:
                min = j
        array[i], array[min] = array[min], array[i]
    if return_time:
        elapsed = time.perf_counter() - t0
        return array, round(elapsed, 6)
    return array, None

# Merge sort algorithm
def merge_sort(array, *, return_time: bool = True):
    t0 = time.perf_counter() if return_time else None

    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    if len(array) <= 1:
        sorted_array = array
    else:
        mid = len(array) // 2
        left_half = merge_sort(array[:mid], return_time=False)[0]
        right_half = merge_sort(array[mid:], return_time=False)[0]
        sorted_array = merge(left_half, right_half)

    if return_time:
        elapsed = time.perf_counter() - t0
        return sorted_array, round(elapsed, 6)
    return sorted_array, None

# Quick sort algorithm
def quick_sort(array, *, return_time: bool = True):
    t0 = time.perf_counter() if return_time else None

    if len(array) <= 1:
        sorted_array = array
    else:
        pivot = array[len(array) // 2]
        left = [x for x in array if x < pivot]
        middle = [x for x in array if x == pivot]
        right = [x for x in array if x > pivot]
        sorted_array = quick_sort(left, return_time=False)[0] + middle + quick_sort(right, return_time=False)[0]

    if return_time:
        elapsed = time.perf_counter() - t0
        return sorted_array, round(elapsed, 6)
    return sorted_array, None


if 'Age' not in nzru.columns:
    raise KeyError("No 'Age' column found in the dataset.")

records = nzru.to_dict('records')
keyed = [(int(rec['Age']), i, rec) for i, rec in enumerate(records)]

def df_from_keyed(keyed_list):
    """Rebuild a DataFrame from the keyed list preserving original columns."""
    recs = [t[2] for t in keyed_list]
    return pd.DataFrame(recs, columns=nzru.columns)

# 1) Selection sort (in-place)
sel_input = keyed.copy()
sel_sorted, sel_time = selection_sort(sel_input, return_time=True)
sel_df = df_from_keyed(sel_sorted)
print("\nSelection sort (by Age) — time:", sel_time)
print(f"Showing first 10 rows (of {len(sel_df)})")
print(sel_df.head(10).to_string(index=False))

# 2) Merge sort (returns a new list)
mer_input = keyed.copy()
mer_sorted, mer_time = merge_sort(mer_input, return_time=True)
mer_df = df_from_keyed(mer_sorted)
print("\nMerge sort (by Age) — time:", mer_time)
print(f"Showing first 10 rows (of {len(mer_df)})")
print(mer_df.head(10).to_string(index=False))

# 3) Quick sort
qk_input = keyed.copy()
qk_sorted, qk_time = quick_sort(qk_input, return_time=True)
qk_df = df_from_keyed(qk_sorted)
print("\nQuick sort (by Age) — time:", qk_time)
print(f"Showing first 10 rows (of {len(qk_df)})")
print(qk_df.head(10).to_string(index=False))

# Verification with pandas (stable sort)
pd_sorted = nzru.sort_values('Age', kind='stable').reset_index(drop=True)
print("\nPandas sort_values (for verification):")
print(f"Showing first 10 rows (of {len(pd_sorted)})")
print(pd_sorted.head(10).to_string(index=False))






