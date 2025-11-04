from colorama import Fore, Style
from utils import clear_screen
from auth import login, register
from admin import menu_admin
from user_menu import menu_user

def main():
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


if __name__ == "__main__":
    main()
