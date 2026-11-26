class Pesanan:
    # Constructor berparameter
    def __init__(
        self, no_pesanan="", nama_pemesan="", no_meja="", metode_pembayaran=""
    ):
        # Atribut private (Encapsulation)
        self.no_pesanan = no_pesanan
        self.nama_pesanan = nama_pemesan
        self.__no_meja = no_meja
        self.__metode_pembayaran = metode_pembayaran
        self.__items = []

    # Getter
    def get_no_meja(self):
        return self.__no_meja

    def get_metode_pembayaran(self):
        return self.__metode_pembayaran

    def get_items(self):
        return self.__items

    def get_jumlah_pesanan(self):
        total_item = 0
        for item, jumlah, jenis in self.__items:
            total_item += jumlah
        return total_item

    # Method untuk menambahkan item ke pesanan & mengurangi stok menu asli
    def tambah_items(self, menu_asli, item_pesanan, jumlah, jenis):
        if jumlah <= 0:
            print("Jumlah pesanan harus lebih dari 0!")
            return False
        if not menu_asli.kurangi_menu(jumlah):
            print(
                f"Stok {menu_asli.get_nama_menu()} tidak mencukupi! (Sisa stok: {menu_asli.get_stok_menu()})"
            )
            return False
        self.__items.append([item_pesanan, jumlah, jenis])
        return True

    # Method untuk menghitung total harga seluruh item yang dipesan
    def hitung_total_harga(self):
        total = 0
        for item, jumlah, jenis in self.__items:
            total += item.get_harga_menu() * jumlah
        return total

    # Method untuk mencetak detail/struk pesanan
    def detail_pesanan(self):
        print("\n=========== DETAIL PESANAN ===========")
        print(f"No Pesanan       : {self.no_pesanan}")
        print(f"Nama Pemesan     : {self.nama_pesanan}")
        print(f"Nomor Meja       : {self.get_no_meja()}")
        print(f"Jenis Pembayaran : {self.get_metode_pembayaran()}")
        print("-" * 38)

        if not self.__items:
            print("Belum ada item yang dipesan.")
        else:
            for i, (item, jumlah, jenis) in enumerate(self.__items, start=1):
                subtotal = item.get_harga_menu() * jumlah
                print(
                    f"{i}. {item.get_nama_menu()} - Rp{item.get_harga_menu()} x {jumlah} = Rp{subtotal}"
                )

                # Menampilkan atribut khusus menggunakan getter subclass
                if jenis == "Makanan":
                    print(
                        f"   [Makanan] Kategori: {item.get_kategori()} | Pedas: {item.get_pedas()} | Estimasi: {item.get_estimasi()} mnt"
                    )
                elif jenis == "Minuman":
                    print(
                        f"   [Minuman] Suhu: {item.get_suhu()} | Ukuran: {item.get_ukuran()} | Gula: {item.get_gula()}"
                    )

            print("-" * 38)
            print(f"Total Item       : {self.get_jumlah_pesanan()}")
            print(f"Total Harga      : Rp{self.hitung_total_harga()}")
        print("=" * 38)
