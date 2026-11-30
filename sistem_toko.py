from abc import ABC, abstractmethod
from laptop import Laptop
from pelanggan import Pelanggan


class KriteriaFilter(ABC):
    """Kontrak dasar untuk setiap aturan penyaringan laptop (OCP, LSP, ISP)."""

    @abstractmethod
    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        """Mengembalikan True jika laptop memenuhi kriteria."""
        raise NotImplementedError


class FilterStokTersedia(KriteriaFilter):
    """Meloloskan laptop yang stoknya lebih dari 0."""

    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        return laptop.tersedia()


class FilterBudgetMaksimal(KriteriaFilter):
    """Meloloskan laptop dengan harga <= budget maksimal pelanggan."""

    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        return laptop.harga <= pelanggan.budget_maksimal


class FilterKategori(KriteriaFilter):
    """Meloloskan laptop sesuai kategori kebutuhan pelanggan."""

    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        return laptop.kategori == pelanggan.kebutuhan


class FilterMerk(KriteriaFilter):
    """Contoh perluasan kriteria baru (OCP) tanpa mengubah SistemToko."""

    def __init__(self, merk_target: str | None = None):
        self.merk_target = merk_target.lower().strip() if merk_target else None

    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        if not self.merk_target:
            return True
        return laptop.merk.lower() == self.merk_target


class SistemToko:
    """Class pengendali untuk katalog, rekomendasi, dan transaksi kasir."""

    def __init__(self, daftar_filter: list[KriteriaFilter] | None = None):
        self._daftar_laptop: list[Laptop] = []
        self._daftar_filter: list[KriteriaFilter] = daftar_filter or [
            FilterStokTersedia(),
            FilterBudgetMaksimal(),
            FilterKategori(),
        ]

    @property
    def daftar_laptop(self) -> list[Laptop]:
        return list(self._daftar_laptop)

    def tambah_laptop(self, laptop: Laptop):
        """Menambahkan objek Laptop ke katalog toko."""
        self._daftar_laptop.append(laptop)

    def cari_rekomendasi(self, pelanggan: Pelanggan) -> list[Laptop]:
        """Menyaring laptop berdasarkan seluruh kriteria filter aktif."""
        return [
            laptop
            for laptop in self._daftar_laptop
            if all(aturan.cocok(laptop, pelanggan) for aturan in self._daftar_filter)
        ]

    def cari_alternatif_termurah(self, jumlah: int = 3) -> list[Laptop]:
        """Menampilkan alternatif laptop tersedia dengan harga terendah."""
        tersedia = [item for item in self._daftar_laptop if item.tersedia()]
        tersedia.sort(key=lambda item: item.harga)
        return tersedia[:jumlah]

    def proses_transaksi(self, indeks_laptop: int, jumlah: int = 1) -> tuple[bool, str]:
        """Memproses pembelian laptop dan mengurangi stok lewat Laptop.kurangi_stok()."""
        if indeks_laptop < 1 or indeks_laptop > len(self._daftar_laptop):
            return False, "Nomor laptop tidak valid."

        laptop = self._daftar_laptop[indeks_laptop - 1]
        if not laptop.tersedia():
            return False, f"Stok {laptop.merk} {laptop.tipe} sedang kosong."

        if laptop.kurangi_stok(jumlah):
            total = laptop.harga * jumlah
            return (
                True,
                f"Transaksi berhasil: {jumlah}x {laptop.merk} {laptop.tipe} "
                f"(Total: Rp {total:,.0f}). Sisa stok: {laptop.stok} unit.",
            )

        return False, f"Stok {laptop.merk} {laptop.tipe} tidak mencukupi."

    def tampilkan_semua_katalog(self):
        """Menampilkan seluruh daftar produk laptop di toko."""
        print("\n================ DAFTAR KATALOG LAPTOP ================")
        if not self._daftar_laptop:
            print("Katalog laptop masih kosong.")
            return

        for idx, laptop in enumerate(self._daftar_laptop, start=1):
            print(f"No. {idx}")
            laptop.tampilkan_info()
