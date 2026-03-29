#!/usr/bin/env python3
"""Heap sort implementation. Zero dependencies."""

def heap_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n // 2 - 1, -1, -1): _sift_down(a, n, i)
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        _sift_down(a, i, 0)
    return a

def _sift_down(arr, n, i):
    largest = i
    l, r = 2*i+1, 2*i+2
    if l < n and arr[l] > arr[largest]: largest = l
    if r < n and arr[r] > arr[largest]: largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _sift_down(arr, n, largest)

class MinHeap:
    def __init__(self): self.data = []
    def push(self, val):
        self.data.append(val)
        i = len(self.data) - 1
        while i > 0:
            p = (i-1)//2
            if self.data[p] > self.data[i]:
                self.data[p], self.data[i] = self.data[i], self.data[p]
                i = p
            else: break
    def pop(self):
        if not self.data: raise IndexError
        self.data[0], self.data[-1] = self.data[-1], self.data[0]
        val = self.data.pop()
        if self.data:
            i, n = 0, len(self.data)
            while True:
                smallest = i; l, r = 2*i+1, 2*i+2
                if l < n and self.data[l] < self.data[smallest]: smallest = l
                if r < n and self.data[r] < self.data[smallest]: smallest = r
                if smallest == i: break
                self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
                i = smallest
        return val
    def peek(self): return self.data[0] if self.data else None
    def __len__(self): return len(self.data)

if __name__ == "__main__":
    print(heap_sort([3,1,4,1,5,9,2,6]))
