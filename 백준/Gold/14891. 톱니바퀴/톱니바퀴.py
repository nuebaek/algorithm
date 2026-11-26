import sys
input = sys.stdin.readline

graph = [list(input().strip()) for _ in range(4)]
k = int(input())

def rotate(n, d):
    if d == 1:
        graph[n] = [graph[n][-1]] + graph[n][:-1]

    else:
        graph[n] = graph[n][1:] + [graph[n][0]]


for _ in range(k):
    n, d = map(int, input().split())
    n -= 1 
    
    direction = [0, 0, 0, 0]
    direction[n] = d

    if n >= 1 and graph[n-1][2] != graph[n][6]:
        direction[n-1] = -direction[n]

        if n >= 2 and graph[n-2][2] != graph[n-1][6]:
            direction[n-2] = -direction[n-1]

            if n >= 3 and graph[n-3][2] != graph[n-2][6]:
                direction[n-3] = -direction[n-2]

    if n <= 2 and graph[n][2] != graph[n+1][6]:
        direction[n+1] = -direction[n]

        if n <= 1 and graph[n + 1][2] != graph[n+2][6]:
            direction[n+2] = -direction[n+1]

        if n == 0 and graph[n+2][2] != graph[n+3][6]:
            direction[n+3] = -direction[n+2]

    for i in range(4):
        if direction[i] != 0:
            rotate(i, direction[i])

answer = 0

if graph[0][0] == '1':
    answer += 1
if graph[1][0] == '1':
    answer += 2
if graph[2][0] == '1':
    answer += 4
if graph[3][0] == '1':
    answer += 8

print(answer)