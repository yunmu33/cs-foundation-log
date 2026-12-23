x, y = map(int, input().split())
n = int(input())
count_x = 0
count_y = 0
for _ in range(n):
    a, b, c, d = map(int, input().split())
    if b == d:
        continue
    if b == a + c:
        x -= 1
        count_x += 1
    if d == a + c:
        y -= 1
        count_y += 1
    if x == -1 or y == -1:
        if x == -1:
            print('A')
            print(count_y)
        else:
            print("B")
            print(count_x)
        break
