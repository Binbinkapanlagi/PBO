from laptop import Laptop
from pelanggan import Pelanggan
from sistem_toko import SistemToko


def inisialisasi_data_toko() -> SistemToko:
    """Menyiapkan katalog laptop yang bervariasi agar hasil rekomendasi lebih kaya."""
    toko = SistemToko()
    data_awal = [
        # Kategori Office (9 unit)
        Laptop("Asus", "Vivobook Go 14", "office", 6_500_000, 5, ram_gb=8, prosesor="Ryzen 3", penyimpanan_gb=512),
        Laptop("Lenovo", "IdeaPad Slim 3", "office", 7_200_000, 4, ram_gb=8, prosesor="Core i3", penyimpanan_gb=512),
        Laptop("Acer", "Aspire 5", "office", 8_000_000, 0, ram_gb=16, prosesor="Core i5", penyimpanan_gb=512),
        Laptop("Dell", "Vostro 14", "office", 7_800_000, 6, ram_gb=8, prosesor="Core i3", penyimpanan_gb=512),
        Laptop("Asus", "ExpertBook B1", "office", 9_200_000, 3, ram_gb=16, prosesor="Core i5", penyimpanan_gb=512),
        Laptop("HP", "Pavilion Aero 13", "office", 9_800_000, 4, ram_gb=16, prosesor="Ryzen 5", penyimpanan_gb=512),
        Laptop("Acer", "Swift Go 14", "office", 10_500_000, 4, ram_gb=16, prosesor="Core Ultra 5", penyimpanan_gb=512),
        Laptop("Lenovo", "ThinkBook 14", "office", 10_200_000, 5, ram_gb=16, prosesor="Ryzen 5", penyimpanan_gb=512),
        Laptop("HP", "14s DQ5", "office", 6_900_000, 4, ram_gb=8, prosesor="Core i5", penyimpanan_gb=512),

        # Kategori Gaming (10 unit)
        Laptop("HP", "Victus 15", "gaming", 11_000_000, 4, ram_gb=8, prosesor="Ryzen 5", penyimpanan_gb=512),
        Laptop("Acer", "Nitro V 15", "gaming", 11_800_000, 5, ram_gb=16, prosesor="Core i5", penyimpanan_gb=512),
        Laptop("MSI", "Cyborg 15", "gaming", 12_200_000, 3, ram_gb=16, prosesor="Core i7", penyimpanan_gb=512),
        Laptop("Asus", "TUF Gaming F15", "gaming", 12_500_000, 4, ram_gb=16, prosesor="Core i7", penyimpanan_gb=512),
        Laptop("Asus", "TUF Gaming A15", "gaming", 12_800_000, 3, ram_gb=16, prosesor="Ryzen 7", penyimpanan_gb=512),
        Laptop("Lenovo", "LOQ 15", "gaming", 13_200_000, 4, ram_gb=16, prosesor="Ryzen 7", penyimpanan_gb=512),
        Laptop("HP", "Victus 16", "gaming", 14_200_000, 3, ram_gb=16, prosesor="Core i7", penyimpanan_gb=512),
        Laptop("Lenovo", "Legion Slim 5", "gaming", 16_000_000, 2, ram_gb=16, prosesor="Ryzen 7", penyimpanan_gb=1024),
        Laptop("Acer", "Predator Helios Neo 16", "gaming", 19_500_000, 0, ram_gb=16, prosesor="Core i7", penyimpanan_gb=1024),
        Laptop("Asus", "ROG Strix G16", "gaming", 21_000_000, 2, ram_gb=16, prosesor="Core i9", penyimpanan_gb=1024),

        # Kategori Editing (7 unit)
        Laptop("Dell", "Inspiron 15", "editing", 9_400_000, 3, ram_gb=16, prosesor="Core i5", penyimpanan_gb=512),
        Laptop("Apple", "MacBook Air M1", "editing", 11_500_000, 3, ram_gb=8, prosesor="Apple M1", penyimpanan_gb=256),
        Laptop("Asus", "Vivobook Pro 15", "editing", 12_900_000, 4, ram_gb=16, prosesor="Ryzen 7", penyimpanan_gb=512),
        Laptop("MSI", "Prestige 14", "editing", 13_500_000, 2, ram_gb=16, prosesor="Core i5", penyimpanan_gb=512),
        Laptop("Apple", "MacBook Air M2", "editing", 15_500_000, 3, ram_gb=16, prosesor="Apple M2", penyimpanan_gb=512),
        Laptop("Lenovo", "Yoga 7", "editing", 14_800_000, 2, ram_gb=16, prosesor="Core Ultra 7", penyimpanan_gb=1024),
        Laptop("Asus", "ProArt Studiobook 16", "editing", 18_500_000, 2, ram_gb=32, prosesor="Core i9", penyimpanan_gb=1024),

        # Kategori Programming (6 unit)
        Laptop("HP", "ProBook 450", "programming", 10_900_000, 3, ram_gb=16, prosesor="Core i5", penyimpanan_gb=512),
        Laptop("Lenovo", "ThinkPad E14", "programming", 11_200_000, 4, ram_gb=16, prosesor="Ryzen 5", penyimpanan_gb=512),
        Laptop("Asus", "Zenbook 14 OLED", "programming", 14_500_000, 3, ram_gb=16, prosesor="Core Ultra 7", penyimpanan_gb=512),
        Laptop("Lenovo", "ThinkPad T14", "programming", 15_800_000, 2, ram_gb=32, prosesor="Ryzen 7", penyimpanan_gb=1024),
        Laptop("Dell", "Latitude 5440", "programming", 13_900_000, 4, ram_gb=16, prosesor="Core i7", penyimpanan_gb=512),
        Laptop("Apple", "MacBook Pro 14 M3", "programming", 24_500_000, 2, ram_gb=18, prosesor="Apple M3", penyimpanan_gb=512),
    ]
    for laptop in data_awal:
        toko.tambah_laptop(laptop)
    return toko


def input_teks_wajib(pesan: str, pesan_error: str) -> str:
    """Meminta input teks yang tidak boleh kosong."""
    while True:
        nilai = input(pesan).strip()
        if not nilai:
            print(f">> Error/Peringatan: {pesan_error}")
            continue
        return nilai


def input_budget_valid() -> float:
    """Meminta input nominal budget yang valid (wajib diisi & angka > 0)."""
    while True:
        raw = input("Masukkan Batas Budget Maksimal (Rp): ").strip()
        if raw == "":
            print(">> Error/Peringatan: Batas budget maksimal tidak boleh kosong!")
            continue
        try:
            nominal = float(raw)
            if nominal <= 0:
                print(">> Error/Peringatan: Nominal budget harus lebih dari 0!")
                continue
            return nominal
        except ValueError:
            print(">> Error/Peringatan: Input budget tidak valid! Masukkan angka saja.")


def input_ram_wajib() -> int:
    """Meminta input minimal RAM (GB) yang wajib diisi dan > 0."""
    while True:
        raw = input("Masukkan Minimal RAM (GB) [mis. 8 / 16 / 32]: ").strip()
        if raw == "":
            print(">> Error/Peringatan: Minimal RAM tidak boleh kosong!")
            continue
        try:
            nilai = int(raw)
            if nilai <= 0:
                print(">> Error/Peringatan: Minimal RAM harus lebih dari 0 GB!")
                continue
            return nilai
        except ValueError:
            print(">> Error/Peringatan: Masukkan angka bulat saja!")


def input_penyimpanan_wajib() -> int:
    """Meminta input minimal kapasitas SSD (GB) yang wajib diisi dan > 0."""
    while True:
        raw = input("Masukkan Minimal Penyimpanan SSD (GB) [mis. 256 / 512 / 1024]: ").strip()
        if raw == "":
            print(">> Error/Peringatan: Minimal penyimpanan SSD tidak boleh kosong!")
            continue
        try:
            nilai = int(raw)
            if nilai <= 0:
                print(">> Error/Peringatan: Minimal penyimpanan harus lebih dari 0 GB!")
                continue
            return nilai
        except ValueError:
            print(">> Error/Peringatan: Masukkan angka bulat saja!")


def input_bilangan_bulat(pesan: str) -> int:
    """Meminta input bilangan bulat yang wajib diisi."""
    while True:
        raw = input(pesan).strip()
        if raw == "":
            print(">> Error/Peringatan: Input angka tidak boleh kosong!")
            continue
        try:
            return int(raw)
        except ValueError:
            print(">> Error/Peringatan: Masukkan angka bulat yang valid!")


def menu_cari_rekomendasi(toko: SistemToko) -> None:
    print("\n--- INPUT DATA PREFERENSI & SPESIFIKASI PEMBELI ---")
    nama = input_teks_wajib(
        "Masukkan Nama Pembeli: ",
        "Nama pembeli tidak boleh kosong!",
    )
    budget = input_budget_valid()
    print("Pilihan Kategori Kebutuhan: [Office / Gaming / Editing / Programming]")
    kebutuhan = input_teks_wajib(
        "Masukkan Kategori Kebutuhan: ",
        "Kategori kebutuhan tidak boleh kosong!",
    )
    ram_minimal = input_ram_wajib()
    prosesor_target = input_teks_wajib(
        "Masukkan Preferensi Prosesor [mis. Core i5 / Core i7 / Ryzen 5 / Ryzen 7 / M1 / M2 / M3]: ",
        "Preferensi prosesor tidak boleh kosong!",
    )
    penyimpanan_minimal = input_penyimpanan_wajib()

    pelanggan = Pelanggan(
        nama=nama,
        budget_maksimal=budget,
        kebutuhan=kebutuhan,
        ram_minimal=ram_minimal,
        prosesor_target=prosesor_target,
        penyimpanan_minimal=penyimpanan_minimal,
    )
    print("\n" + pelanggan.tampilkan_preferensi())

    rekomendasi = toko.cari_rekomendasi(pelanggan)
    print(f"\n================ HASIL REKOMENDASI UNTUK {pelanggan.nama.upper()} ================")
    if rekomendasi:
        print(f"Ditemukan {len(rekomendasi)} Laptop yang sesuai kriteria:")
        for laptop in rekomendasi:
            print(laptop.tampilkan_info())
            print("-" * 55)
    else:
        print(
            ">> Maaf, tidak ada laptop yang sesuai kriteria budget/kategori/spesifikasi "
            "atau stok sedang kosong."
        )
        alternatif = toko.cari_alternatif_termurah()
        if alternatif:
            print("\nOpsi Alternatif Laptop Tersedia (Harga Terendah):")
            for laptop in alternatif:
                print(laptop.tampilkan_info())
                print("-" * 55)


def menu_transaksi_kasir(toko: SistemToko) -> None:
    toko.tampilkan_semua_katalog()
    nomor = input_bilangan_bulat("Masukkan Nomor Laptop yang dibeli (0 untuk batal): ")
    if nomor == 0:
        print(">> Transaksi dibatalkan.")
        return
    jumlah = input_bilangan_bulat("Masukkan Jumlah Unit: ")
    berhasil, pesan = toko.proses_transaksi(nomor, jumlah)
    prefix = ">> Transaksi berhasil:" if berhasil else ">> Gagal:"
    if berhasil and pesan.startswith("Transaksi berhasil:"):
        print(">> " + pesan)
    else:
        print(f"{prefix} {pesan}")


def main() -> None:
    toko = inisialisasi_data_toko()
    while True:
        print("\n============================================================")
        print("      SISTEM KASIR & REKOMENDASI LAPTOP TOKO OFFLINE")
        print("============================================================")
        print("1. Lihat Semua Katalog Laptop")
        print("2. Cari Rekomendasi Laptop untuk Pembeli")
        print("3. Proses Transaksi Pembelian (Kasir)")
        print("4. Keluar Sistem")
        print("============================================================")

        pilihan = input("Pilih menu (1-4): ").strip()
        if pilihan == "1":
            toko.tampilkan_semua_katalog()
        elif pilihan == "2":
            menu_cari_rekomendasi(toko)
        elif pilihan == "3":
            menu_transaksi_kasir(toko)
        elif pilihan == "4":
            print("Terima kasih telah menggunakan sistem.")
            break
        else:
            print(">> Pilihan menu tidak valid! Silakan pilih 1-4.")


if __name__ == "__main__":
    main()
