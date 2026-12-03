def quick_sort(scores):
    if len(scores) <= 1:
        return scores
    pivot = scores[len(scores) // 2]
    higher = [x for x in scores if x > pivot]
    equal = [x for x in scores if x == pivot]
    lower = [x for x in scores if x < pivot]
    return quick_sort(higher) + equal + quick_sort(lower)


#high_scores = [340, 820, 150, 999, 430, 275]
#print(quick_sort(high_scores))

import sys
import time
import random

sys.setrecursionlimit(2000)

def quicksort_demo():
    already_sorted = list(range(200000))
    start = time.perf_counter()
    quick_sort(already_sorted)
    print("Sorted-input quicksort time:", time.perf_counter() - start)

    random_data = list(range(200000))
    random.shuffle(random_data)
    start = time.perf_counter()
    quick_sort(random_data)
    print("Random-input quicksort time:", time.perf_counter() - start)

#quicksort_demo()


def quicksort_bad_pivot(scores):
    if len(scores) <= 1:
        return scores
    pivot = scores[0]   # always the FIRST element -- a bad choice on sorted input
    higher = [x for x in scores[1:] if x > pivot]
    equal = [x for x in scores if x == pivot]
    lower = [x for x in scores[1:] if x < pivot]
    return quicksort_bad_pivot(higher) + equal + quicksort_bad_pivot(lower)

already_sorted = list(range(1500))
start = time.perf_counter()
quicksort_bad_pivot(already_sorted)
print("Bad pivot, sorted input:", time.perf_counter() - start)   # noticeably slower -- O(n^2)!

random_data = list(range(1500))
random.shuffle(random_data)
start = time.perf_counter()
quicksort_bad_pivot(random_data)
print("Bad pivot, random input:", time.perf_counter() - start)   # much faster