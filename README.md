Aplikasi Kasir Restoran merupakan aplikasi berbasis Command Line Interface (CLI) yang dikembangkan menggunakan bahasa pemrograman Python dengan menerapkan paradigma Object-Oriented Programming (OOP). Aplikasi ini dirancang untuk membantu operasional kasir dalam mengelola daftar menu restoran serta mencatat transaksi pesanan pelanggan secara terstruktur melalui antarmuka terminal berbasis teks.

Sistem ini memodelkan entitas dunia nyata ke dalam beberapa kelas yang saling terintegrasi, yaitu kelas induk Menu untuk mengelola data dasar hidangan (ID, nama, harga, dan stok), kelas turunan Makanan dan Minuman yang mewarisi atribut Menu sekaligus menyimpan detail spesifik pesanan (seperti kategori, tingkat kepedasan, estimasi waktu saji, suhu, ukuran, dan tingkat gula), serta kelas Pesanan yang menangani pencatatan transaksi pelanggan, pengurangan stok otomatis, dan perhitungan total harga. 

Fitur utama yang tersedia di dalam aplikasi meliputi:

•	Manajemen Data Menu: Menambah data menu baru lengkap dengan validasi input, menampilkan seluruh daftar menu, mencari menu berdasarkan nama, serta mengubah detail nama, harga, dan stok menu. 

•	Pemantauan Ketersediaan Stok: Mengecek status ketersediaan setiap menu secara real-time (tersedia atau habis) berdasarkan sisa stok yang ada.

•	Pencatatan Transaksi Pesanan: Memproses satu atau lebih item pesanan dalam satu transaksi pelanggan sesuai kategori makanan atau minuman, memperbarui sisa stok menu secara otomatis, serta menampilkan rincian struk pembayaran beserta total biaya keseluruhan. 
