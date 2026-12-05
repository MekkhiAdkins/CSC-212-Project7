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
        
# Discussion Question 7 - Reverse order
alist = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]

print("Question 7 - Reverse Order")
print("Original list:", alist)
shellSort(alist)
print("Sorted list:", alist)

print()

# Discussion Question 8 - Characters
alist = ['P', 'Y', 'T', 'H', 'O', 'N']

print("Question 8 - Characters")
print("Original list:", alist)
shellSort(alist)
print("Sorted list:", alist)
