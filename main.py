from menu import Menu
from makanan import Makanan
from minuman import Minuman
from pesanan import Pesanan

# Inisialisasi data awal menu menggunakan constructor berparameter
menu1 = Menu("MN-1", "Ramen", 20000, 10)
menu2 = Menu("MN-2", "Juice Jeruk", 10000, 15)

daftar_menu = [menu1, menu2]

# Inisialisasi objek Pesanan awal
pesanan = Pesanan()

while True:
    print("\n======= MENU KASIR RESTORAN =======")
    print("1. Tambah Menu")
    print("2. Tampilkan Menu")
    print("3. Cari Menu")
    print("4. Ubah Menu")
    print("5. Cek Status Menu")
    print("6. Tambah Pesanan")
    print("7. Lihat Detail Pesanan")
    print("0. Keluar")
    print("-" * 35)
    pilih = input("Pilih (0-7): ")

    # 1. Tambah Data Menu
    if pilih == "1":
        print("\n     TAMBAH MENU")
        print("-" * 22)
        try:
            menu_baru = Menu()
            menu_baru.tambah_menu()
            daftar_menu.append(menu_baru)
            print("Menu berhasil ditambahkan!")
        except ValueError as e:
            print(f"Input gagal: {e}")
        input("\nEnter untuk kembali...")

    # 2. Tampilkan Data Menu
    elif pilih == "2":
        print("\n     DAFTAR MENU")
        print("-" * 22)
        if not daftar_menu:
            print("Belum ada menu.")
        else:
            for item in daftar_menu:
                item.tampilkan_menu()
        input("Enter untuk kembali...")

    # 3. Cari Data Menu
    elif pilih == "3":
        print("\n     CARI MENU")
        print("-" * 22)
        nama = input("Masukkan Nama Menu: ")
        ditemukan = False

        for item in daftar_menu:
            if item.cari_menu(nama):
                print("\n     Menu Ditemukan")
                print("-" * 22)
                item.tampilkan_menu()
                ditemukan = True

        if not ditemukan:
            print("Data tidak ditemukan.")
        input("\nEnter untuk kembali...")

    # 4. Ubah Data Menu
    elif pilih == "4":
        print("\n     UBAH MENU")
        print("-" * 22)
        nama = input("Masukkan Nama Menu: ")
        menu_terpilih = None

        for item in daftar_menu:
            if item.cari_menu(nama):
                menu_terpilih = item
                break

        if menu_terpilih is None:
            print("Data tidak ditemukan.")
            input("\nEnter untuk kembali...")
            continue

        print("\nMenu ditemukan:")
        menu_terpilih.tampilkan_menu()

        while True:
            print("Apa yang Ingin Diubah?")
            print("1. Nama Menu")
            print("2. Harga Menu")
            print("3. Stok Menu")
            print("0. Kembali")
            print("-" * 22)

            subpilih = input("Pilih (0-3): ")
            try:
                if subpilih == "1":
                    nama_baru = input("Masukkan Nama Baru : ")
                    if menu_terpilih.ubah_nama(nama_baru):
                        print("Nama menu berhasil diubah!\n")
                    else:
                        print("Nama tidak valid!\n")

                elif subpilih == "2":
                    harga_baru = int(input("Masukkan Harga Baru: "))
                    if menu_terpilih.ubah_harga(harga_baru):
                        print("Harga menu berhasil diubah!\n")
                    else:
                        print("Harga tidak boleh negatif!\n")

                elif subpilih == "3":
                    stok_baru = int(input("Masukkan Stok Baru : "))
                    if menu_terpilih.ubah_stok(stok_baru):
                        print("Stok menu berhasil diubah!\n")
                    else:
                        print("Stok tidak boleh negatif!\n")

                elif subpilih == "0":
                    break
                else:
                    print("Pilihan tidak valid!\n")

            except ValueError:
                print("Input gagal: Harga dan stok harus berupa angka!\n")

    # 5. Cek Status Ketersediaan Menu
    elif pilih == "5":
        print("\n                 STATUS KETERSEDIAAN MENU")
        print("-" * 55)
        if not daftar_menu:
            print("Belum ada menu.")
        else:
            for item in daftar_menu:
                item.status_menu()
        input("\nEnter untuk kembali...")

    # 6. Tambah Pesanan (Menggunakan Subclass Makanan / Minuman)
    # 6. Tambah Pesanan (Bisa memesan beberapa item sekaligus)
    elif pilih == "6":
        print("\n     TAMBAH PESANAN")
        print("-" * 22)
        if not daftar_menu:
            print("Belum ada menu yang tersedia.")
            input("\nEnter untuk kembali...")
            continue

        if pesanan.no_pesanan != "":
            buat_baru = input(
                f"Lanjutkan pesanan {pesanan.no_pesanan} ({pesanan.nama_pesanan})? (y/n): "
            ).lower()
            if buat_baru == "n":
                pesanan = Pesanan()

        if pesanan.no_pesanan == "":
            no_psn = input("No Pesanan       : ")
            nama_pemesan = input("Nama Pemesan     : ")
            no_meja = input("Nomor Meja       : ")
            metode = input("Metode Bayar     : ")
            pesanan = Pesanan(no_psn, nama_pemesan, no_meja, metode)

        while True:
            print("\nDaftar Menu Tersedia:")
            for i, item in enumerate(daftar_menu, start=1):
                print(
                    f"{i}. {item.get_nama_menu()} - Rp{item.get_harga_menu()} (Stok: {item.get_stok_menu()})"
                )

            try:
                nomor = int(input("\nPilih nomor menu : "))
                if nomor < 1 or nomor > len(daftar_menu):
                    print("Nomor menu tidak valid!")
                else:
                    menu_dipilih = daftar_menu[nomor - 1]
                    jumlah_beli = int(input("Jumlah pesan     : "))

                    if jumlah_beli <= 0 or jumlah_beli > menu_dipilih.get_stok_menu():
                        print(
                            f"Stok tidak mencukupi! (Sisa stok: {menu_dipilih.get_stok_menu()})"
                        )
                    else:
                        print("\nPilih Jenis Pesanan:")
                        print("1. Makanan")
                        print("2. Minuman")
                        jenis = input("Pilih jenis (1-2): ")

                        if jenis == "1":
                            item_pesanan = Makanan(
                                menu_dipilih.id_menu,
                                menu_dipilih.get_nama_menu(),
                                menu_dipilih.get_harga_menu(),
                                menu_dipilih.get_stok_menu(),
                            )
                            item_pesanan.input_detail_makanan()
                            jenis_str = "Makanan"

                            if pesanan.tambah_items(
                                menu_dipilih, item_pesanan, jumlah_beli, jenis_str
                            ):
                                print("\nMakanan berhasil ditambahkan ke pesanan!")

                        elif jenis == "2":
                            item_pesanan = Minuman(
                                menu_dipilih.id_menu,
                                menu_dipilih.get_nama_menu(),
                                menu_dipilih.get_harga_menu(),
                                menu_dipilih.get_stok_menu(),
                            )
                            item_pesanan.input_detail_minuman()
                            jenis_str = "Minuman"

                            if pesanan.tambah_items(
                                menu_dipilih, item_pesanan, jumlah_beli, jenis_str
                            ):
                                print("\nMinuman berhasil ditambahkan ke pesanan!")

                        else:
                            print("Jenis pesanan tidak valid!")

            except ValueError:
                print("Input gagal: Pastikan angka diisi dengan benar!")

            lagi = input("\nTambah item pesanan lagi? (y/n): ").lower()
            if lagi != "y":
                break

        input("\nEnter untuk kembali...")

    # 7. Lihat Detail Pesanan
    elif pilih == "7":
        pesanan.detail_pesanan()
        input("\nEnter untuk kembali...")

    # 0. Keluar dari Program
    elif pilih == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")
