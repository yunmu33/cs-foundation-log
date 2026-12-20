n, s = map(int, input().split())
data = list(map(int, input().split()))
left = 0
right = 0
d = data[0]
max = 0
while right != n - 1:
    if (d <= s):
        right += 1
        d += data[right]
        if right - left > max and d <= s:
            max = right - left
    else:
        d -= data[left]
        left += 1

print(max + 1)
