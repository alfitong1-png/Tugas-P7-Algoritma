def fibonacci(n):
    a, b = 0, 1
    deret = []
    for _ in range(n):
        deret.append(a)
        a, b = b, a + b
    return deret

while True:
    print("\n=== MENU PILIHAN ===")
    print("1. Barisan Fibonacci")
    print("2. Perkalian M x N")
    print("0. Keluar")
    
    pilihan = input("Masukkan pilihan Anda: ")

    if pilihan == '1':
        jumlah = int(input("Masukkan jumlah barisan Fibonacci: "))
        print(f"Barisan Fibonacci ({jumlah} angka): {fibonacci(jumlah)}")
    
    elif pilihan == '2':
        m = int(input("Masukkan nilai M: "))
        n = int(input("Masukkan nilai N: "))
        hasil = m * n
        print(f"Hasil dari {m} x {n} adalah: {hasil}")
    
    elif pilihan == '0':
        print("Terima kasih! Program selesai.")
        break
    
    else:
        print("Pilihan tidak valid, silakan coba lagi.")