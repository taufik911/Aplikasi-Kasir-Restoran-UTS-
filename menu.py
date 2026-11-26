class Menu:
    # Method Constructor
    def __init__(self, id_menu="", nama_menu="", harga_menu=0, stok_menu=0):
        if harga_menu < 0 or stok_menu < 0:
            raise ValueError("Harga/Stok tidak valid (tidak boleh negatif)")
        self.id_menu = id_menu
        self.__nama_menu = nama_menu
        self.__harga_menu = harga_menu
        self.__stok_menu = stok_menu

    # Getter untuk mengakses atribut private
    def get_nama_menu(self):
        return self.__nama_menu

    def get_harga_menu(self):
        return self.__harga_menu

    def get_stok_menu(self):
        return self.__stok_menu

    # Method untuk input data menu baru
    def tambah_menu(self):
        id_baru = input("ID Menu      : ")
        nama_baru = input("Nama Menu    : ")
        if not id_baru.strip() or not nama_baru.strip():
            raise ValueError("ID Menu dan Nama Menu tidak boleh kosong!")
        try:
            harga = int(input("Harga Menu   : "))
            stok = int(input("Stok Menu    : "))
        except ValueError:
            raise ValueError("Harga dan Stok harus berupa angka!")

        if harga < 0 or stok < 0:
            raise ValueError("Harga dan Stok tidak boleh minus!")

        self.id_menu = id_baru
        self.__nama_menu = nama_baru
        self.__harga_menu = harga
        self.__stok_menu = stok

    # Method untuk menampilkan data menu
    def tampilkan_menu(self):
        print("ID Menu      :", self.id_menu)
        print("Nama Menu    :", self.get_nama_menu())
        print("Harga Menu   :", self.get_harga_menu())
        print("Stok Menu    :", self.get_stok_menu())
        print()

    # Method untuk menghitung total harga stok
    def hitung_nilai_menu(self):
        return self.__harga_menu * self.__stok_menu

    # Method untuk mencari menu
    def cari_menu(self, nama_menu):
        return self.get_nama_menu().lower() == nama_menu.lower()

    # Method untuk mengubah nama menu
    def ubah_nama(self, nama_baru):
        if not nama_baru.strip():
            return False
        self.__nama_menu = nama_baru
        return True

    # Method untuk mengubah harga menu
    def ubah_harga(self, harga_baru):
        if harga_baru < 0:
            return False
        self.__harga_menu = harga_baru
        return True

    # Method untuk mengubah stok menu
    def ubah_stok(self, stok_menu_baru):
        if stok_menu_baru < 0:
            return False
        self.__stok_menu = stok_menu_baru
        return True

    # Method untuk mengurangi stok saat menu dipesan
    def kurangi_menu(self, kurang):
        if kurang <= 0 or kurang > self.__stok_menu:
            return False
        self.__stok_menu -= kurang
        return True

    # Method untuk mengecek status ketersediaan stok menu
    def status_menu(self):
        status = "Tersedia" if self.get_stok_menu() > 0 else "Habis / Tidak Tersedia"
        print(
            f"Nama Menu : {self.get_nama_menu()} | Stok : {self.get_stok_menu()} | Status : {status}"
        )
