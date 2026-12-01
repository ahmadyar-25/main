"""Task 5: Given a square 2D matrix (list of lists), write two separate list comprehensions:
1.	Extract the primary diagonal elements (top-left to bottom-right).
2.	Flatten the matrix into a single 1D list containing only even numbers.
Sample Input: matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Expected Output:
•	Diagonal: [1, 5, 9]
•	Evens: [2, 4, 6, 8]

Solution:
"""
#primary diagonal elements
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
diagonals=[matrix[i][i] for i in range(len(matrix))]
print("Diagonals: ",diagonals)
#even numbers
even_list=[j for i in matrix for j in i if j%2==0]
print("Evens: ",even_list)
