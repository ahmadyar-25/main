#Task 1: Given a list of server response times (in milliseconds),
# remove the first two and last two readings (outliers), and
# return the remaining middle readings in reverse order.

#Sample Input: times = [120, 45, 32, 28, 41, 39, 35, 210]
#Solution:

times = [120, 45, 32, 28, 41, 39, 35, 210]
res=times[-3:1:-1]
print(res)
