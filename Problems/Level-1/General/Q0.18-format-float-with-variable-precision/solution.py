"""
Problem: Q0.18 - Format Float with Variable Precision
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

val, k= input().split()
print(f"{float(val):.{int(k)}f}")
