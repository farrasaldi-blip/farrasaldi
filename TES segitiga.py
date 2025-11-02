def cetak_segitiga_siku(kata):
    """
    Mencetak segitiga siku-siku menggunakan karakter dari kata yang diberikan.
    """
    panjang_kata = len(kata)
    # Loop luar mengontrol jumlah baris
    for i in range(panjang_kata):
        # Loop dalam (atau cara singkat Python) mencetak karakter
        # dari awal kata hingga indeks saat ini (i+1)
        print(kata[:i+1])

# Contoh penggunaan:
kata_input = input("Masukkan sebuah kata: ")
cetak_segitiga_siku(kata_input)