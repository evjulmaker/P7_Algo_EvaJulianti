def fibonacci(N):
    hasil = []
    a, b = 1, 1
    for i in range(N):
        hasil.append(a)
        a, b = b, a + b
    return hasil

while True:
    print("\n--Menu Pilihan--")
    print("1. Barisan Fibonacci")
    print("2. M kali N")
    print("0. Exit")

    pilihan = input("pilih menu: ")

    if pilihan == "1":
        N = int(input("\nMasukkan Jumlah Suku: "))

        if N <= 0:
            print("Jumlah suku harus lebih dari 0!")
            continue
        
        deret = fibonacci(N)

        print(f"Barisan Fibonacci sebanyak {N} suku: ")
        for i in deret:
            print(i, end=" ")
        print()

    elif pilihan == "2":
        M = int(input("\nMasukkan Suatu Bilangan Bulat: "))
        N = int(input("Masukkan Suatu Bilangan Pengali: "))

        hasil = M * N
        print(f"{M} x {N} = {hasil}")

    elif pilihan == "0":
        print("Anda Telah Keluar. TERIMAKASIH!")
        break

    else:
        print("Input harus angka! Coba lagi.")