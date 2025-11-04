import os
from prettytable import PrettyTable
from colorama import Fore, Style, init

# Inisialisasi colorama
init(autoreset=True)


# === DATA GLOBAL ===
users = {
    1: {"username": "admin", "password": "123", "role": "admin"},
    2: {"username": "user", "password": "123", "role": "user"}
}

midlaners = {
    1: {"nama": "Lunox", "tipe": "Burst", "items": ["Genius Wand", "Glowing Wand", "Arcane Boots", "Lightning Truncheon", "Holy Crystal", "Blood Wings"]},
    2: {"nama": "Yve", "tipe": "Poke", "items": ["Enchanted Talisman", "Glowing Wand", "Demon Shoes", "Feather of Heaven", "Divine Glaive", "Blood Wings"]},
    3: {"nama": "Kagura", "tipe": "Burst", "items": ["Genius Wand", "Glowing Wand", "Arcane Boots", "Lightning Truncheon", "Holy Crystal", "Blood Wings"]}
}


# === UTILITAS ===
def clear_screen():
    """Membersihkan layar terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')


def tampilkan_midlaner():
    """Menampilkan daftar hero midlaner dalam bentuk tabel."""
    table = PrettyTable()
    table.field_names = [Fore.YELLOW + "ID", "Nama", "Tipe", "Item" + Style.RESET_ALL]

    for idh, data in midlaners.items():
        items = "\n".join(data["items"])
        table.add_row([idh, data["nama"], data["tipe"], items])

    print(Fore.CYAN + "=== DAFTAR HERO MIDLANER ===" + Style.RESET_ALL)
    print(table)


# === AUTENTIKASI ===
def login(username, password):
    """Melakukan proses login user."""
    for id_user, data in users.items():
        if data["username"] == username and data["password"] == password:
            return {"id": id_user, **data}
    return None


def register():
    """Mendaftarkan akun baru."""
    clear_screen()
    print("=== REGISTER ===")
    username = input("Username baru: ")
    password = input("Password baru: ")

    try:
        if username == "" or password == "":
            raise ValueError("Username dan password tidak boleh kosong!")

        if any(u["username"] == username for u in users.values()):
            raise ValueError("Username sudah digunakan!")

        new_id = max(users.keys()) + 1 if users else 1
        users[new_id] = {"username": username, "password": password, "role": "user"}
        print(Fore.GREEN + "Akun berhasil dibuat!" + Style.RESET_ALL)
    except ValueError as e:
        print(Fore.RED + f"Error: {e}" + Style.RESET_ALL)
    finally:
        input("Tekan Enter untuk kembali...")


# === ADMIN FUNCTIONALITY ===
def tambah_hero(nama, tipe, items):
    """Menambahkan hero baru ke daftar midlaner."""
    try:
        if nama == "" or tipe == "":
            raise ValueError("Nama dan tipe tidak boleh kosong!")

        new_id = max(midlaners.keys()) + 1 if midlaners else 1
        midlaners[new_id] = {"nama": nama, "tipe": tipe, "items": items}
        print(Fore.GREEN + "Hero berhasil ditambahkan!" + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + f"Terjadi kesalahan: {e}" + Style.RESET_ALL)


def hapus_hero():
    """Menghapus hero berdasarkan ID."""
    clear_screen()
    tampilkan_midlaner()
    try:
        id_hero = int(input("Masukkan ID Hero yang ingin dihapus: "))
        if id_hero in midlaners:
            del midlaners[id_hero]
            print(Fore.GREEN + "Hero berhasil dihapus!" + Style.RESET_ALL)
        else:
            print(Fore.RED + "ID tidak ditemukan!" + Style.RESET_ALL)
    except ValueError:
        print(Fore.RED + "Input harus berupa angka!" + Style.RESET_ALL)
    input("Tekan Enter untuk kembali...")


# === MENU ADMIN ===
def menu_admin():
    """Menu khusus admin."""
    while True:
        clear_screen()
        print(Fore.MAGENTA + "=== MENU ADMIN ===" + Style.RESET_ALL)
        print("1. Lihat Hero Midlaner")
        print("2. Tambah Hero")
        print("3. Hapus Hero")
        print("4. Logout")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            clear_screen()
            tampilkan_midlaner()
            input("Tekan Enter untuk kembali...")

        elif pilihan == "2":
            clear_screen()
            print("=== TAMBAH HERO ===")
            nama = input("Nama hero: ")
            tipe = input("Tipe hero (Burst/Poke): ")
            items = []
            print("Masukkan maksimal 6 item (ketik '-' untuk berhenti):")

            while len(items) < 6:
                item = input(f"Item {len(items)+1}: ")
                if item == "-":
                    break
                if item:
                    items.append(item)

            tambah_hero(nama, tipe, items)
            input("Tekan Enter untuk kembali...")

        elif pilihan == "3":
            hapus_hero()

        elif pilihan == "4":
            break

        else:
            print(Fore.RED + "Pilihan tidak valid!" + Style.RESET_ALL)
            input("Tekan Enter untuk kembali...")


# === MENU USER ===
def menu_user():
    """Menu untuk user biasa."""
    while True:
        clear_screen()
        print(Fore.BLUE + "=== MENU USER ===" + Style.RESET_ALL)
        print("1. Lihat Hero Midlaner")
        print("2. Logout")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            clear_screen()
            tampilkan_midlaner()
            input("Tekan Enter untuk kembali...")
        elif pilih == "2":
            break
        else:
            print(Fore.RED + "Pilihan tidak valid!" + Style.RESET_ALL)
            input("Tekan Enter untuk kembali...")


# === PROGRAM UTAMA ===
def main():
    """Fungsi utama program."""
    user_aktif = None
    while True:
        clear_screen()
        print(Fore.YELLOW + "=== LIST ITEM MIDLANER MOBILE LEGENDS ===" + Style.RESET_ALL)
        print("1. Login")
        print("2. Register")
        print("3. Keluar")

        menu = input("Pilih menu: ")

        if menu == "1":
            clear_screen()
            print(Fore.CYAN + "=== LOGIN ===" + Style.RESET_ALL)
            username = input("Username: ")
            password = input("Password: ")

            user_aktif = login(username, password)

            if user_aktif is None:
                print(Fore.RED + "Username atau password salah!" + Style.RESET_ALL)
                input("Tekan Enter untuk kembali...")
                continue

            print(Fore.GREEN + f"Login berhasil! Selamat datang, {user_aktif['role'].capitalize()} {user_aktif['username']}!" + Style.RESET_ALL)
            input("Tekan Enter untuk melanjutkan...")

            if user_aktif["role"] == "admin":
                menu_admin()
            else:
                menu_user()

        elif menu == "2":
            register()

        elif menu == "3":
            clear_screen()
            print(Fore.YELLOW + "Terima kasih telah menggunakan program ini!" + Style.RESET_ALL)
            break

        else:
            print(Fore.RED + "Pilihan tidak valid!" + Style.RESET_ALL)
            input("Tekan Enter untuk kembali...")


# === EKSEKUSI ===
if __name__ == "__main__":
    main()
