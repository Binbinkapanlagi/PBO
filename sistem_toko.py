from abc import ABC, abstractmethod
from laptop import Laptop
from pelanggan import Pelanggan


class KriteriaFilter(ABC):
    """Kontrak abstrak untuk aturan penyaringan kandidat laptop."""

    @abstractmethod
    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        raise NotImplementedError


class FilterStokTersedia(KriteriaFilter):
    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        return laptop.tersedia()


class FilterBudgetMaksimal(KriteriaFilter):
    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        return laptop.harga <= pelanggan.budget_maksimal


class FilterKategori(KriteriaFilter):
    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        return laptop.kategori == pelanggan.kebutuhan


class FilterRamMinimal(KriteriaFilter):
    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        if pelanggan.ram_minimal is None:
            return True
        return laptop.ram_gb >= pelanggan.ram_minimal


class FilterProsesor(KriteriaFilter):
    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        if not pelanggan.prosesor_target:
            return True
        return pelanggan.prosesor_target in laptop.prosesor.lower()


class FilterPenyimpananMinimal(KriteriaFilter):
    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        if pelanggan.penyimpanan_minimal is None:
            return True
        return laptop.penyimpanan_gb >= pelanggan.penyimpanan_minimal


class FilterMerk(KriteriaFilter):
    def __init__(self, merk_target: str | None = None) -> None:
        self.merk_target = merk_target.lower().strip() if merk_target else None

    def cocok(self, laptop: Laptop, pelanggan: Pelanggan) -> bool:
        if not self.merk_target:
            return True
        return laptop.merek.lower() == self.merk_target


class SistemToko:
    """Mengelola katalog laptop, rekomendasi, alternatif, dan transaksi kasir."""

    def __init__(
        self,
        daftar_laptop: list[Laptop] | None = None,
        daftar_filter: list[KriteriaFilter] | None = None,
    ) -> None:
        self._daftar_laptop: list[Laptop] = list(daftar_laptop) if daftar_laptop else []
        self._daftar_filter: list[KriteriaFilter] = (
            list(daftar_filter)
            if daftar_filter is not None
            else [
                FilterStokTersedia(),
                FilterBudgetMaksimal(),
                FilterKategori(),
                FilterRamMinimal(),
                FilterProsesor(),
                FilterPenyimpananMinimal(),
            ]
        )

    @property
    def daftar_laptop(self) -> list[Laptop]:
        return list(self._daftar_laptop)

    def tambah_laptop(self, laptop: Laptop) -> None:
        self._daftar_laptop.append(laptop)

    def tampilkan_semua_katalog(self) -> None:
        print("\n================ DAFTAR KATALOG LAPTOP ================")
        if not self._daftar_laptop:
            print("Katalog laptop masih kosong.")
            return
        for idx, laptop in enumerate(self._daftar_laptop, start=1):
            print(laptop.tampilkan_info(idx))
            print("-" * 55)

    def cari_rekomendasi(self, pelanggan: Pelanggan) -> list[Laptop]:
        """Menyaring laptop yang memenuhi seluruh aturan pada self._daftar_filter."""
        return [
            laptop
            for laptop in self._daftar_laptop
            if all(aturan.cocok(laptop, pelanggan) for aturan in self._daftar_filter)
        ]

    def cari_alternatif_termurah(self, batas: int = 3) -> list[Laptop]:
        """Mengembalikan beberapa laptop tersedia dengan harga terendah."""
        tersedia = [laptop for laptop in self._daftar_laptop if laptop.tersedia()]
        tersedia.sort(key=lambda item: item.harga)
        return tersedia[:batas]

    def proses_transaksi(self, nomor_laptop: int, jumlah: int) -> tuple[bool, str]:
        """Memproses pembelian berdasarkan nomor urut katalog (1-based) dan jumlah unit."""
        if nomor_laptop < 1 or nomor_laptop > len(self._daftar_laptop):
            return False, "Nomor laptop tidak valid."
        laptop_terpilih = self._daftar_laptop[nomor_laptop - 1]
        return laptop_terpilih.kurangi_stok(jumlah)
