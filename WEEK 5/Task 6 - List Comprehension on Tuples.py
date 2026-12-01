'''Task 6: Given a list of daily stock prices and a window size k,
generate a list of tuples where each tuple contains
(window_start_index, average_price) for every contiguous slice of length k.
Round averages to 2 decimal places.
Sample Input: prices = [100, 102, 104, 103, 105, 110], k = 3
Solution:
'''
prices = [100, 102, 104, 103, 105, 110]
k=3
updated_list=[(i,round(sum(prices[i:i+k])/k,2)) for i in range(len(prices)-k+1)]
print(updated_list)
