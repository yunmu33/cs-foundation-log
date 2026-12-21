str = input()
m = {'G': 0, 'P': 0, 'L': 0, 'T': 0}
for i in range(len(str)):
    if str[i] == 'G' or str[i] == 'g':
        m['G'] += 1
    if str[i] == 'p' or str[i] == 'P':
        m['P'] += 1
    if str[i] == 'L' or str[i] == 'l':
        m['L'] += 1
    if str[i] == 'T' or str[i] == 't':
        m['T'] += 1

while m['G'] != 0 or m['P'] != 0 or m['L'] != 0 or m['T'] != 0:
    if m['G'] != 0:
        print('G', end='')
        m['G'] -= 1
    if m['P'] != 0:
        print('P', end='')
        m['P'] -= 1
    if m['L'] != 0:
        print('L', end='')
        m['L'] -= 1
    if m['T'] != 0:
        print('T', end='')
        m['T'] -= 1
