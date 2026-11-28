while True: 

    print("================================")
    print("     COMPUTER LOGIC TOOLKIT")
    print("================================")

    print("1. Binary to Decimal")
    print("2. Decimal to Binary")
    print("3. Decimal to Hexadecimal")
    print("4. Binary to Hexadecimal")
    print("5. Simulasi Gerbang Logika")
    print("6. Keluar")

    pilihan = input("Choose a menu (1-6): ")

    if pilihan == "1":
       binary = input("Masukkan bilangan biner: ")
       decimal = int(binary, 2)
       print(f"Decimal: {decimal}")

    elif pilihan == "2":
        decimal = int(input("Masukkan bilangan desimal: "))
        binary = bin(decimal)[2:]
        print(f"Binary: {binary}")

    elif pilihan == "3":
        decimal = int(input("Masukkan bilangan desimal: "))
        hexadecimal = hex(decimal)[2:].upper()
        print(f"Hexadecimal: {hexadecimal}")

    elif pilihan == "4":
        binary = input("Masukkan bilangan biner: ")
        decimal = int(binary, 2)
        hexadecimal = hex(decimal)[2:].upper()
        print(f"Hasil hexadecimal: {hexadecimal}")

    elif pilihan == "5":
      while True:

        print("Simulasi Gerbang Logika")
        print("1. Gerbang AND")
        print("2. Gerbang OR")
        print("3. Gerbang NOT")
        print("4. Kembali ke menu utama")
        gate_choice = input("Pilih gerbang (1-4): ")

        if gate_choice == "1":
            a = int(input("Masukkan nilai pertama (0 atau 1): "))
            b = int(input("Masukkan nilai kedua (0 atau 1): "))
            if a not in [0, 1] or b not in [0, 1]:
                print("Input tidak valid. Harap masukkan 0 atau 1.")
                continue
            result = a & b
            print(f"Hasil AND: {result}")

        elif gate_choice == "2":
            a = int(input("Masukkan nilai pertama (0 atau 1): "))
            b = int(input("Masukkan nilai kedua (0 atau 1): "))
            if a not in [0, 1] or b not in [0, 1]:
                print("Input tidak valid. Harap masukkan 0 atau 1.")
                continue
            result = a | b
            print(f"Hasil OR: {result}")

        elif gate_choice == "3":
            a = int(input("Masukkan nilai (0 atau 1): "))
            if a not in [0, 1]:
                print("Input tidak valid. Harap masukkan 0 atau 1.")
                continue
            result = 1 - a
            print(f"Hasil NOT: {result}")
        elif gate_choice == "4":
            print("Kembali ke menu utama.")
            break    

        else:
            print("Pilihan tidak valid untuk gerbang logika.")