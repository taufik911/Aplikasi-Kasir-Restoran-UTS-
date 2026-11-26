from menu import Menu


class Makanan(Menu):
    # Constructor berparameter mewarisi atribut Menu + atribut khusus Makanan
    def __init__(
        self,
        id_menu="",
        nama_menu="",
        harga_menu=0,
        stok_menu=0,
        kategori="",
        pedas=0,
        estimasi=0,
    ):
        super().__init__(id_menu, nama_menu, harga_menu, stok_menu)
        # Atribut private khusus Makanan
        self.__kategori = kategori
        self.__pedas = pedas
        self.__estimasi = estimasi

    # Getter atribut private
    def get_kategori(self):
        return self.__kategori

    def get_pedas(self):
        return self.__pedas

    def get_estimasi(self):
        return self.__estimasi

    # Method untuk menginput pesanan
    def input_detail_makanan(self):
        self.__kategori = input("Kategori (Kuah/Goreng/dll) : ")
        self.__pedas = int(input("Level Pedas (0-5)          : "))
        self.__estimasi = int(input("Estimasi Saji (menit)      : "))

    # Method untuk menampilkan Makanan
    def tampilkan_menu(self):
        print("Kategori     :", self.get_kategori())
        print("Level Pedas  :", self.get_pedas())
        print("Estimasi     :", self.get_estimasi(), "menit\n")
