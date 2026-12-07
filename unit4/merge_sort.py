# divide the list into list segments, compairing the segments for order recursively

def merge_sort(scores):
    if len(scores) <= 1:
        return scores
    
    mid = len(scores) // 2
    left = merge_sort(scores[:mid])
    right = merge_sort(scores[mid:])

    return merge(left, right) # writing this later

def merge(left, right):
    # combine the 2 sorted lists
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] >= right[j]:   # descending order: higher score first
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


print(merge_sort([340, 820, 150, 999, 430, 275]))

