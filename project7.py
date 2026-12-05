def shellSort(alist):
    """Determine and reduce the gap sizes."""

    gap = len(alist) // 2

    while gap > 0:
        print("Current gap:", gap)
        gap = gap // 2


# Test the function
alist = [12, 7, 9, 4, 2, 8, 5, 1]
shellSort(alist)
