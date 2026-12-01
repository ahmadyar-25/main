"""Task 4: Given a raw list of temperature readings containing
invalid "ERR" strings and None values, extract only the
valid numeric readings, convert them from Celsius to Fahrenheit (F=C1.8+32),
and round each result to 1 decimal place.
Sample Input: raw_temps = [22.5, "ERR", 18.0, None, 30.2, "ERR", 0.0]
Solution:
"""
raw_temps = [22.5, "ERR", 18.0, None, 30.2, "ERR", 0.0]
new_temps=[round(i*1.8+32,1) for i in raw_temps if isinstance(i,(int,float))]
print(new_temps)

"""Explanation:
•	if-else before for → Choose between values.
•	if after for → Filter out unwanted elements.
In case, you don’t want to include else case, use if after the for expression.
"""