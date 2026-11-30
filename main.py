from models.laptop import Laptop
from models.pelanggan import Pelanggan
from services.sistem_toko import SistemToko


def inisialisasi_data_toko(toko: SistemToko):
    """Mengisi data awal produk laptop ke dalam katalog toko."""
    data_awal = [
        Laptop("Asus", "Vivobook Go 14", "office", 6500000, 5),
        Laptop("Lenovo", "IdeaPad Slim 3", "office", 7200000, 3),
        Laptop("Acer", "Aspire 5", "office", 8000000, 0),
        Laptop("Asus", "TUF Gaming F15", "gaming", 12500000, 4),
        Laptop("Lenovo", "Legion Slim 5", "gaming", 16000000, 2),
        Laptop("HP", "Victus 15", "gaming", 11000000, 3),
        Laptop("Apple", "MacBook Air M1", "editing", 11500000, 2),
        Laptop("MSI", "Prestige 14", "editing", 13500000, 1),
    ]
    for item in data_awal:
        toko.tambah_laptop(item)


def input_budget_valid() -> float:
    """Meminta input budget positif dari staf toko."""
    while True:
        try:
            budget = float(input("Masukkan Batas Budget Maksimal (Rp): "))
            if budget <= 0:
                print(">> Nominal budget harus lebih dari 0!")
                continue
            return budget
        except ValueError:
            print(">> Error: Harap masukkan angka yang valid untuk budget!")


def menu_transaksi(toko: SistemToko):
    """Menangani alur kasir sederhana untuk pembelian laptop."""
    toko.tampilkan_semua_katalog()
    try:
        no_laptop = int(input("Masukkan Nomor Laptop yang dibeli (0 untuk batal): "))
        if no_laptop == 0:
            print(">> Transaksi dibatalkan.")
            return
        jumlah = int(input("Masukkan Jumlah Unit: "))
        sukses, pesan = toko.proses_transaksi(no_laptop, jumlah)
        print(f">> {pesan}" if sukses else f">> Gagal: {pesan}")
    except ValueError:
        print(">> Error: Nomor laptop dan jumlah unit harus berupa bilangan bulat!")


def main():
    toko = SistemToko()
    inisialisasi_data_toko(toko)

    while True:
        print("\n==================================================")
        print("   SISTEM KASIR & REKOMENDASI LAPTOP TOKO OFFLINE  ")
        print("==================================================")
        print("1. Lihat Semua Katalog Laptop")
        print("2. Cari Rekomendasi Laptop untuk Pembeli")
        print("3. Proses Transaksi Pembelian (Kasir)")
        print("4. Keluar Sistem")
        print("==================================================")

        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            toko.tampilkan_semua_katalog()

        elif pilihan == "2":
            print("\n--- INPUT DATA PREFERENSI PEMBELI ---")
            nama = input("Masukkan Nama Pembeli: ").strip()
            budget = input_budget_valid()

            print("\nPilihan Kategori Kebutuhan: [Office / Gaming / Editing]")
            kebutuhan = input("Masukkan Kategori Kebutuhan: ").strip()

            pelanggan = Pelanggan(nama, budget, kebutuhan)
            pelanggan.tampilkan_preferensi()

            hasil_rekomendasi = toko.cari_rekomendasi(pelanggan)

            print(f"\n================ HASIL REKOMENDASI UNTUK {pelanggan.nama.upper()} ================")
            if hasil_rekomendasi:
                print(f"Ditemukan {len(hasil_rekomendasi)} laptop yang sesuai kriteria:\n")
                for laptop in hasil_rekomendasi:
                    laptop.tampilkan_info()
            else:
                print(">> Maaf, tidak ada laptop yang sesuai kriteria budget/kategori atau stok sedang kosong.")
                alternatif = toko.cari_alternatif_termurah()
                if alternatif:
                    print("\n--- Opsi Alternatif Laptop Tersedia (Harga Terendah) ---")
                    for laptop in alternatif:
                        laptop.tampilkan_info()

        elif pilihan == "3":
            menu_transaksi(toko)

        elif pilihan == "4":
            print("\nTerima kasih! Program selesai dijalankan.")
            break
        else:
            print(">> Pilihan menu tidak valid. Silakan pilih angka 1 sampai 4!")


if __name__ == "__main__":
    main()
