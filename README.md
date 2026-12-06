# \# CSC 212 Project 7 — Shell Sort

# 

# Author: Mekkhi Adkins  

# Course: CSC 212 — Data Structures

# 

# \## Program Description

# 

# This program implements the Shell Sort algorithm to organize lists in ascending order using decreasing gap sizes.

# 

# \## Design and Implementation

# 

# The program consists of two main functions:

# 

# \- `shellSort()` determines the gap sizes and starting positions of each sublist.

# \- `gapInsertionSort()` sorts each sublist by shifting larger elements and inserting smaller elements into their correct positions.

# 

# Both functions modify the original list directly and do not return a value.

# 

# The program assumes that the elements in each list can be compared with one another.

# 

# \## Algorithm Outline

# 

# 1\. Calculate the initial gap by dividing the list length by two using integer division.

# 2\. Identify the starting positions of the sublists.

# 3\. Sort each sublist using gapped insertion sort.

# 4\. Display the list after completing the current gap.

# 5\. Reduce the gap by half.

# 6\. Repeat until the gap reaches zero.

# 

# \## Time Complexity

# 

# Shell Sort has a commonly reported average-case time complexity of O(n^1.5). Its performance depends on the gap sequence used.

# 

# \## Testing

# 

# The program was tested using Discussion Questions 7 and 8 from the textbook.

# 

# \- Question 7: A list of integers in reverse order.

# \- Question 8: A list of characters spelling PYTHON.

# 

# Both tests successfully sorted the lists in ascending order. The program displays the intermediate results after each gap to demonstrate how the algorithm works.

# 

# \## Reflection

# 

# I developed the program in smaller sections, beginning with gap control and sublist starting positions before implementing the sorting function.

# 

# The most challenging parts were understanding integer division, how the gaps decrease, and how elements are shifted within sublists. Testing each section individually helped me understand how the two functions work together.

# 

# \## References

# 

# \- https://runestone.academy/ns/books/published/pythonds/SortSearch/TheShellSort.html

# \- https://runestone.academy/ns/books/published/pythonds/SortSearch/DiscussionQuestions.html

# \- https://uisacad5.uis.edu/\~broge2/dsa/lecture4/lecture4.html

