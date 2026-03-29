def selectionSort(arr):
    n = len(arr)
    for i in range(n-1):
        min_idx = i
        for j in range(i+1, n):
            if arr[min_idx] > arr[j]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
        
if __name__ == "__main__":
    import random
    lst = [random.randint(1, 1000) for _ in range(100)] # kes
    a = selectionSort(lst)
    print(a)