"""
Author: Mekkhi Adkins
Course: CSC 212 - Data Structures
Programming Assignment: Project 7

Program Description:
This program implements the Shell Sort algorithm to sort
lists in ascending order using decreasing gap sizes.
The program demonstrates the algorithm using two datasets
from the textbook discussion questions.

Reference:
Runestone Academy - 6.10. The Shell Sort
"""

def shellSort(alist):
    """Sort a list using the Shell Sort algorithm."""
    """
    Sort a list in ascending order using decreasing gaps.

    Parameter:
        alist: A list of comparable elements.

    Returns:
        None. The original list is modified directly.
    """
    gap = len(alist) // 2

    while gap > 0:

        for start in range(gap):
            gapInsertionSort(alist, start, gap)

        print("After gap", gap, ":", alist)

        gap = gap // 2

def gapInsertionSort(alist, start, gap):
        """
    Sort a sublist using gapped insertion sort.

    Parameters:
        alist: The original list.
        start: The starting index of the sublist.
        gap: The distance between sublist elements.

    Returns:
        None. The original list is modified directly.
    """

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
