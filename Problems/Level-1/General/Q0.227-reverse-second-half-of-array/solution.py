"""
Problem: Q0.227 - Reverse Second Half of Array
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-31
Language: python
"""

n=int(input())
arr=list(map(int,input().split()))
left=n//2
right=n-1
while left < right:
    temp= arr[left]
    arr[left]=arr[right]
    arr[right]=temp
  
    left +=1
    right -=1
print(*arr)
