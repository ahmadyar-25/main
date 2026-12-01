'''Task 3: Given a list of (x, y) coordinate tuples, swap the x and y
values for any point where x > y, leaving all other points unchanged.
Sample Input: points = [(2, 5), (8, 3), (4, 4), (9, 1)]
Solution:
'''
points = [(2, 5), (8, 3), (4, 4), (9, 1)]
swap=[(y,x) if x>y else (x,y) for x,y in points]
print(swap)
