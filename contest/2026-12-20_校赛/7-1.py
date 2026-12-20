p, w, s = map(int, input().split())
if s == 0:
    print("Position Error")
elif p < 20:
    print("Low Battery")
elif w > 10:
    print("Strong Wind")
elif p < 50 or w > 5:
    print("Caution")
else:
    print("Ready")
