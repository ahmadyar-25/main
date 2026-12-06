'''Task 2: Given a list of daily task statuses, replace every second task
starting from index 1 with "completed", and insert "audit" immediately after the
third element without overwriting existing items.
Sample Input: tasks = ["done", "pending", "done", "pending", "done", "pending"]
Expected Output: ["done", "completed", "done", "audit", "completed", "done", "completed"]
'''

tasks = ["done", "pending", "done", "pending", "done", "pending"]
tasks[1::2]=["completed"]*len(tasks[1::2])
tasks.insert(3,"audit")

print(tasks)