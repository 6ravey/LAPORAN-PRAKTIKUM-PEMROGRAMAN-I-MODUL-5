def biodata(tahun_lahir, nama_sendiri, asalnya):
    tahun_sekarang = 2026
    umur = tahun_sekarang - tahun_lahir
    
    print(f"\nPerkenalkan Nama Saya : {nama_sendiri}")
    print(f"Umur Saya : {umur}")
    print(f"Saya Adalah Angkatan : {tahun_sekarang}")
    print(f"Asal Saya dari : {asalnya}")

tahun_lahir = int(input())
nama_sendiri = input()
asalnya = input()

biodata(tahun_lahir, nama_sendiri, asalnya)
