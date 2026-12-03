def maksimal(a, b):
    return a if a > b else b

def minimal(a, b):
    return a if a < b else b

n = int(input())

angka_list = list(map(int, input().split()))

maksimalnya = -100000
miniminumnya = 100000

for nilai in angka_list:
    maksimalnya = maksimal(maksimalnya, nilai)
    miniminumnya = minimal(miniminumnya, nilai)

print(f"{maksimalnya} {miniminumnya}")