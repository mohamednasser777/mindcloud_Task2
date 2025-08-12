import re

N, M = map(int, input().split())

matrix = [input() for _ in range(N)]

decoded = ''.join(matrix[r][c] for c in range(M) for r in range(N))

cleaned = re.sub(r'(?<=\w)([^\w]+)(?=\w)', ' ', decoded)

print(cleaned)
