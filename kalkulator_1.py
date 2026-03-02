import math

# Fungsi operasi dasar
def tambah(x, y):
    return x + y

def kurang(x, y):
    return x - y

def kali(x, y):
    return x * y

def bagi(x, y):
    if y == 0:
        return "Error: Pembagian nol"
    return x / y

def pangkat(x, y):
    return x ** y

def modulo(x, y):
    return x % y

def akar(x):
    if x < 0:
        return "Error: Akar negatif"
    return math.sqrt(x)

# Fungsi operasi ilmiah
def sin(x):
    return math.sin(math.radians(x))

def cos(x):
    return math.cos(math.radians(x))

def tan(x):
    return math.tan(math.radians(x))

def log(x):
    return math.log10(x)

def ln(x):
    return math.log(x)

# Evaluasi ekspresi berantai
def evaluasi_ekspresi(ekspresi):
    try:
        hasil = eval(ekspresi)
        return hasil
    except Exception as e:
        return str(e)

# Menu kalkulator
while True:
    print("=== KALKULATOR ARITMATIKA ===")
    print("1. Operasi Dasar")
    print("2. Operasi Ilmiah")
    print("3. Ekspresi Berantai")
    print("4. Keluar")
    pilihan = input("Pilih: ")

    if pilihan == "1":
        print("Operasi Dasar:")
        print("1. +")
        print("2. -")
        print("3. *")
        print("4. /")
        print("5. ^")
        print("6. %")
        print("7. √")
        op = input("Pilih operasi: ")
        if op in ["1", "2", "3", "4", "5", "6"]:
            x = float(input("Angka 1: "))
            y = float(input("Angka 2: "))
            if op == "1":
                print("Hasil:", tambah(x, y))
            elif op == "2":
                print("Hasil:", kurang(x, y))
            elif op == "3":
                print("Hasil:", kali(x, y))
            elif op == "4":
                print("Hasil:", bagi(x, y))
            elif op == "5":
                print("Hasil:", pangkat(x, y))
            elif op == "6":
                print("Hasil:", modulo(x, y))
        elif op == "7":
            x = float(input("Angka: "))
            print("Hasil:", akar(x))
    elif pilihan == "2":
        print("Operasi Ilmiah:")
        print("1. sin")
        print("2. cos")
        print("3. tan")
        print("4. log")
        print("5. ln")
        op = input("Pilih operasi: ")
        x = float(input("Angka: "))
        if op == "1":
            print("Hasil:", sin(x))
        elif op == "2":
            print("Hasil:", cos(x))
        elif op == "3":
            print("Hasil:", tan(x))
        elif op == "4":
            print("Hasil:", log(x))
        elif op == "5":
            print("Hasil:", ln(x))
    elif pilihan == "3":
        ekspresi = input("Masukkan ekspresi: ")
        hasil = evaluasi_ekspresi(ekspresi)
        print("Hasil:", hasil)
    elif pilihan == "4":
        break
    else:
        print("Pilihan tidak valid")