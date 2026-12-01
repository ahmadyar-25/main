'''Task 7: Given a list of player tuples formatted as (username, score, is_active),
 filter out inactive players, sort the remaining players from highest to lowest score,
 keep only the top 3, and format each entry as "Rank <n>: <username> (<score>)".
Sample Input: players = [("Aria", 88, True), ("Kael", 95, False), ("Zane", 91, True), ("Mira", 76, True), ("Lyra", 99, True), ("Dax", 84, True)]
Expected Output: ["Rank 1: Lyra (99)", "Rank 2: Zane (91)", "Rank 3: Aria (88)"]
Solution:
'''

players = [("Aria", 88, True), ("Kael", 95, False), ("Zane", 91, True), ("Mira", 76, True), ("Lyra", 99, True), ("Dax", 84, True)]
filtered_list=[(name,score,val) for name,score,val in players if val]
sorted_list=sorted(filtered_list,key=lambda score:score[1],reverse=True)
sliced_list=sorted_list[:3]
final_list=[f"Rank {rank}: {name} ({score})" for rank,(name,score,_) in enumerate(sliced_list,start=1)]
print(final_list)
