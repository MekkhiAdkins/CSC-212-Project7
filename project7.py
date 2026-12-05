def shellSort(alist):
    """Determine gaps and sublist starting positions."""

    gap = len(alist) // 2

    while gap > 0:
        print("Current gap:", gap)

        # determines the starting index of every sublist for the current gap.
        for start in range(gap):
            print("Starting position:", start)

        gap = gap // 2


# Test the function
alist = [12, 7, 9, 4, 2, 8, 5, 1]
shellSort(alist)
