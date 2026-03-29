def bubbleSort(arr):
    swap, cek = 0, 0
    n = len(arr)
    for i in range(n-1):
        for j in range(n-1-i):
            cek += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swap += 1
    print("swap:", swap)
    print("cek:", cek)
    return arr

def bestBubbleSort(arr):
    swap, cek = 0, 0
    n = len(arr)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            cek += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swap += 1
                swapped = True
                
        if not swapped:
            break
    print("swap =", swap)
    print("cek =", cek)
    return arr

if __name__ == "__main__":
    import random
    # random.seed(20)
    lst = [random.randint(1, 200) for i in range(50)]
    lst0 = lst.copy()
    lst1 = lst.copy()
    lst2 = lst.copy()
    print(lst0)
    print(bubbleSort(lst1))
    print(bestBubbleSort(lst2))
