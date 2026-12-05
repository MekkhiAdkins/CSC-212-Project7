def shellSort(alist):
    """Sort a list using the Shell Sort algorithm."""

    gap = len(alist) // 2

    while gap > 0:

        for start in range(gap):
            gapInsertionSort(alist, start, gap)

        print("After gap", gap, ":", alist)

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

print("Original list:", alist)
shellSort(alist)
print("Sorted list:", alist)
