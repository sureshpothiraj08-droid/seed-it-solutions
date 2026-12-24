"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-24
Language: python
"""

s=input().replace(" ","")
max_char=""
max_count=0
for ch in s:
    c=s.count(ch)
    if c>max_count:
       max_count=c
       max_char=ch
print(max_char +":" + str(max_count))
