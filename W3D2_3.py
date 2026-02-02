"""Week 3 Day 2 exercises."""
"""
Pandas

Pandas installation
Research how pandas works
 

Selection Sort

Research & understand Selection Sort
Write Selection Sort algorithm
Test algorithm against set data
 

Merge Sort

Research & understand Selection Sort
Write Selection Sort algorithm
Test algorithm against set data
 

Quick Sort

Research & understand Selection Sort
Write Selection Sort algorithm
Test algorithm against set data"""

# ---------------------------------------------------------------------------------------------
# Not 100% sure what i'm supposed to be sorting exactly but it does sort the data in the tables
# ---------------------------------------------------------------------------------------------

import pandas as pd
import time
import os

csv_path1 = os.path.join(os.path.dirname(__file__), 'kiwi_data.csv')
csv_path2 = os.path.join(os.path.dirname(__file__), 'temperatures_auckland_data.csv')

if os.path.exists(csv_path1) and os.path.exists(csv_path2):
    csv1 = pd.read_csv(csv_path1)
    csv2 = pd.read_csv(csv_path2)
    print("CSV files loaded.")
    print(csv1.head(), "\n")
    print(csv2.head())
else:
    print(f"Could not find file: {csv_path1 if not os.path.exists(csv_path1) else csv_path2}")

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


# Heap sort algorithm
def heap_sort(array, *, return_time: bool = True):
    """In-place heap sort (max-heap). Returns ascending-sorted list."""
    t0 = time.perf_counter() if return_time else None
    n = len(array)
    if n <= 1:
        if return_time:
            return array, 0.0
        return array, None

    def sift_down(a, start, end):
        root = start
        while True:
            child = 2 * root + 1
            if child >= end:
                return
            swap = root
            if a[swap] < a[child]:
                swap = child
            if child + 1 < end and a[swap] < a[child + 1]:
                swap = child + 1
            if swap == root:
                return
            a[root], a[swap] = a[swap], a[root]
            root = swap

    a = array  # operate in-place on provided list
    # build max-heap
    for start in range((n - 2) // 2, -1, -1):
        sift_down(a, start, n)
    # extract elements
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift_down(a, 0, end)

    if return_time:
        elapsed = time.perf_counter() - t0
        return a, round(elapsed, 6)
    return a, None


# --- Demo: apply sorting algorithms to columns from the loaded CSVs ---
def truncate_sample(lst, head=5, tail=0):
    if lst is None:
        return []
    if tail and len(lst) > head + tail:
        return lst[:head] + ['...'] + lst[-tail:]
    return lst[:head]


def apply_sorts_to_column(df, col, algos):
    """Run each algorithm, print timing/sample, and show the result as a table."""
    series = df[col].dropna()
    arr = series.tolist()
    print(f"\nColumn '{col}' — {len(arr)} values (dtype={series.dtype})")

    # python reference
    try:
        py_ref = sorted(arr)
    except Exception as exc:
        print(f"Skipping column '{col}' — not all values comparable: {exc}")
        return

    t0 = time.perf_counter()
    pd_ref = series.sort_values().tolist()
    pd_time = round((time.perf_counter() - t0), 6)
    print(f"pandas.sort_values(): {pd_time:.6f} seconds (reference)")

    # collect results so we can show them side-by-side in a single table
    results = {}
    times = {}
    oks = {}

    for name, func in algos:
        try:
            res, secs = func(arr.copy(), return_time=True)
        except Exception as exc:
            print(f"  {name}: failed — {exc}")
            continue
        ok = (res == py_ref)
        results[name] = res
        times[name] = secs
        oks[name] = ok
        sample = truncate_sample(res, head=5, tail=5)
        print(f"  {name}: {secs:.6f} seconds — {'OK' if ok else 'WRONG'} — sample: {sample}")

    # build a side-by-side DataFrame where each column is the sorted output from an algorithm
    if results:
        df_side_by_side = pd.DataFrame(results)
        print("\nSorted data table: (Sample of 15 rows)")
        print(df_side_by_side.head(15).to_string(index=False))

        # concise summary table (algorithm | seconds | ok)
        df_summary = pd.DataFrame({
            'Algorithm': list(times.keys()),
            'Seconds': [times[k] for k in times.keys()],
            'Success': [oks[k] for k in times.keys()]
        })
        print("\nSummary:")
        print(df_summary.to_string(index=False))


methods = [("selection_sort", selection_sort), ("merge_sort", merge_sort), ("quick_sort", quick_sort), ("heap_sort", heap_sort)]


def apply_sorts_to_columns(df, cols, algos):
    # Validate columns
    missing = [c for c in cols if c not in df.columns]
    if missing:
        print(f"Skipping multi-column sort — missing columns: {missing}")
        return

    # Collect per-(algo,col) results
    results = {}
    summary_rows = []

    for col in cols:
        series = df[col].dropna()
        arr = series.tolist()

        # python reference
        try:
            py_ref = sorted(arr)
        except Exception as exc:
            print(f"Skipping column '{col}' — not all values comparable: {exc}")
            continue

        for name, func in algos:
            try:
                res, secs = func(arr.copy(), return_time=True)
            except Exception as exc:
                print(f"  {name} on {col}: failed — {exc}")
                continue
            key = f"{name}_{col}"
            results[key] = res
            summary_rows.append({"algorithm": name, "column": col, "seconds": secs, "ok": (res == py_ref)})
            print(f"  {name} on {col}: {secs:.6f} seconds — {'OK' if res == py_ref else 'WRONG'}")

    if not results:
        print("No sortable columns produced results.")
        return

    df_side_by_side = pd.DataFrame(results)
    print("\nSide-by-side sorted columns (first 10 rows):")
    print(df_side_by_side.head(10).to_string(index=False))

    df_summary = pd.DataFrame(summary_rows)
    print("\nSummary:")
    print(df_summary.to_string(index=False))


# run demo for csv1 (unchanged behaviour)
if 'csv1' in globals():
    df = csv1
    num_cols = df.select_dtypes(include='number').columns.tolist()
    obj_cols = df.select_dtypes(include='object').columns.tolist()
    if num_cols:
        apply_sorts_to_column(df, num_cols[0], methods)
    if obj_cols:
        apply_sorts_to_column(df, obj_cols[0], methods)

# run demo for csv2 — prefer Tmin/Tmax where available
if 'csv2' in globals():
    df = csv2
    # prefer explicitly named temperature columns
    temp_cols = []
    for c in ('Tmin', 'Tmax', 'tmin', 'tmax', 'min_temp', 'max_temp'):
        if c in df.columns:
            # normalize column name casing to the one in the DataFrame
            temp_cols.append(c)
    # if both Tmin & Tmax found, apply multi-column sorter and show both together
    if 'Tmin' in df.columns and 'Tmax' in df.columns:
        apply_sorts_to_columns(df, ['Tmin', 'Tmax'], methods)
    elif temp_cols:
        # fallback: run on the first numeric column found among temp-like names
        for c in temp_cols[:2]:
            apply_sorts_to_column(df, c, methods)
    else:
        # original behaviour
        num_cols = df.select_dtypes(include='number').columns.tolist()
        obj_cols = df.select_dtypes(include='object').columns.tolist()
        if num_cols:
            apply_sorts_to_column(df, num_cols[0], methods)
        if obj_cols:
            apply_sorts_to_column(df, obj_cols[0], methods)


