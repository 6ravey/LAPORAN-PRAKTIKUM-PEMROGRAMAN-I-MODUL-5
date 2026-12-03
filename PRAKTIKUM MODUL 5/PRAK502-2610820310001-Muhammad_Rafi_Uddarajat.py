def mutlak(angka):
    if angka < 0:
        return -angka
    return angka

def hitung(nilai1, nilai2):
    return mutlak(nilai1 - nilai2)

def main():
    
    tokens = []
    while len(tokens) < 4:
        try:
            line = input()
            tokens.extend(line.split())
        except EOFError:
            break
            
   
    a = int(tokens[0])
    c = int(tokens[1])
    b = int(tokens[2])
    d = int(tokens[3])
    
    Hasil = hitung(a, b) + hitung(c, d)
    print(mutlak(Hasil))

if __name__ == "__main__":
    main()