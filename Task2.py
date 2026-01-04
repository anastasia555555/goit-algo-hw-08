import heapq

def merge_k_lists(lists):
    min_heap = []
    result = []

    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(min_heap, (lst[0], i, 0))

    while min_heap:
        value, list_idx, element_idx = heapq.heappop(min_heap)
        result.append(value)

        next_idx = element_idx + 1
        if next_idx < len(lists[list_idx]):
            heapq.heappush(
                min_heap,
                (lists[list_idx][next_idx], list_idx, next_idx)
            )

    return result


lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)
print("Відсортований список:", merged_list)
