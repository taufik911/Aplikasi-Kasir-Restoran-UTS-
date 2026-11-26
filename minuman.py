from menu import Menu


class Minuman(Menu):
    # Constructor berparameter mewarisi atribut Menu + atribut khusus Minuman
    def __init__(
        self,
        id_menu="",
        nama_menu="",
        harga_menu=0,
        stok_menu=0,
        suhu="",
        ukuran="",
        gula="",
    ):
        super().__init__(id_menu, nama_menu, harga_menu, stok_menu)
        # Atribut private khusus Minuman
        self.__suhu = suhu
        self.__ukuran = ukuran
        self.__gula = gula

    # Getter atribut private
    def get_suhu(self):
        return self.__suhu

    def get_ukuran(self):
        return self.__ukuran

    def get_gula(self):
        return self.__gula

    # Method untuk input Minuman saat dipesan
    def input_detail_minuman(self):
        self.__suhu = input("Suhu (Panas/Dingin)        : ")
        self.__ukuran = input("Ukuran (Reguler/Large)         : ")
        self.__gula = input("Level Gula (Normal/Less)   : ")

    # Method untuk menampilkan Minuman
    def tampilkan_minuman(self):
        self.tampilkan_menu()
        print("Suhu         :", self.get_suhu())
        print("Ukuran       :", self.get_ukuran())
        print("Level Gula   :", self.get_gula(), "\n")
