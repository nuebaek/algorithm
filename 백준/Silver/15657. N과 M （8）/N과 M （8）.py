import sys
from itertools import combinations_with_replacement

input = sys.stdin.readline

n, m = map(int, input().split())
arr = list(map(int, input().split()))

arr.sort()
ans = list(combinations_with_replacement(arr, m))

for i in ans:
  print(*i)