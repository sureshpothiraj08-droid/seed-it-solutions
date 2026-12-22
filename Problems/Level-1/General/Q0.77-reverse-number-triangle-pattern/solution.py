"""
Problem: Q0.77 - Reverse Number Triangle Pattern
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-22
Language: python
"""

import sys
data=sys.stdin.read().split()
if data:
    n=int(data[0])
    for i in range(1,n+1):
        print("".join(str(j) for j in range(i,0,-1)))
