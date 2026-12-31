"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

s=input()
count ={}
for ch in s:
    if ch !=' ':
        if ch in count:
           count[ch] +=1
        else:
            count[ch]=1
max_char=' '
max_count=0
for ch in s:
    if ch != ' ' and count[ch] >max_count:
       max_count=count[ch]
       max_char=ch
print(max_char + ":" + 
      str(max_count))
