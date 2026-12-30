"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

from collections import Counter 
n=int(input())
a=list(map(int,input().split()))
k=int(input())
c=Counter(a)
ans = sorted(c, key=lambda x: (-c[x],x))
print(*ans[:k])
