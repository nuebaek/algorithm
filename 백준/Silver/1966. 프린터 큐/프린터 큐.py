import sys
from collections import deque
input = sys.stdin.readline


def answer(n, m, importance):
    q = deque(enumerate(importance))
    count = 0

    while q:
        num = max(v for i, v in q)

        if q[0][1] < num:
            idx, value = q.popleft()
            q.append((idx, value))

        else:
            idx, value = q.popleft()
            count += 1

            if idx == m:
                return count


k = int(input())
for _ in range(k):
  n, m = map(int, input().split())
  importance = list(map(int, input().split()))
  print(answer(n, m, importance))