from heap_sort import heap_sort, MinHeap
assert heap_sort([]) == []
assert heap_sort([1]) == [1]
assert heap_sort([3,1,4,1,5,9,2,6]) == [1,1,2,3,4,5,6,9]
import random; random.seed(42)
data = [random.randint(0,1000) for _ in range(500)]
assert heap_sort(data) == sorted(data)
h = MinHeap()
for v in [5,3,7,1,4]: h.push(v)
assert h.peek() == 1
assert h.pop() == 1
assert h.pop() == 3
assert len(h) == 3
print("heap_sort tests passed")
