def shellSort(alist):
    """Determine gaps and sublist starting positions."""

    gap = len(alist) // 2

    while gap > 0:
        print("Current gap:", gap)

        # determines the starting index of every sublist for the current gap.
        for start in range(gap):
            print("Starting position:", start)

        gap = gap // 2


def gapInsertionSort(alist, start, gap):
    """Sort a sublist using gapped insertion sort."""

    for i in range(start + gap, len(alist), gap):
        currentvalue = alist[i]
        position = i

        # Shift larger values forward
        while position >= gap and alist[position - gap] > currentvalue:
            alist[position] = alist[position - gap]
            position = position - gap

        # Insert the saved value
        alist[position] = currentvalue
        
alist = [12, 7, 9, 4, 2, 8, 5, 1]

print("Before:", alist)
gapInsertionSort(alist, 0, 4)
print("After:", alist)
