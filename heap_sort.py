#!/usr/bin/env python3
"""Heap sort — in-place O(n log n) comparison sort."""
import sys, random, time
def heapsort(arr):
    n = len(arr); comps = 0
    def sift(i, n):
        nonlocal comps
        while True:
            largest = i; l = 2*i+1; r = 2*i+2
            comps += 1
            if l < n and arr[l] > arr[largest]: largest = l
            if r < n and arr[r] > arr[largest]: largest = r
            if largest == i: break
            arr[i], arr[largest] = arr[largest], arr[i]; i = largest
    for i in range(n//2-1, -1, -1): sift(i, n)
    for i in range(n-1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]; sift(0, i)
    return comps
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    arr = random.sample(range(n*10), n)
    print(f"Input:  {arr[:20]}{'...' if n>20 else ''}")
    t = time.time(); c = heapsort(arr); t = time.time()-t
    print(f"Sorted: {arr[:20]}{'...' if n>20 else ''}")
    print(f"N={n}, comparisons={c}, time={t:.4f}s")
