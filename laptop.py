# [OOP: Class & Object] Mendefinisikan class Laptop sebagai entitas produk di toko offline
# [SOLID - SRP] Fokus tunggal: mengelola data spesifikasi, ketersediaan, dan pengurangan stok unit laptop
class Laptop:
    """Merepresentasikan entitas produk laptop di toko offline."""

    def __init__(
        self,
        merek: str,
        tipe: str,
        kategori: str,
        harga: float,
        stok: int,
        ram_gb: int = 8,
        prosesor: str = "Standar",
        penyimpanan_gb: int = 512,
    ) -> None:
        # [OOP: Enkapsulasi] Atribut internal (protected/private) untuk menyimpan identitas & spesifikasi laptop
        self._merek = merek.strip()
        self._tipe = tipe.strip()
        self._kategori = kategori.lower().strip()
        # [OOP: Enkapsulasi] Memanggil setter agar nilai awal harga dan stok melewati validasi
        self.harga = harga
        self.stok = stok
        # [OOP: Enkapsulasi] Memanggil setter agar kapasitas RAM dan penyimpanan tervalidasi (> 0)
        self.ram_gb = ram_gb
        self._prosesor = prosesor.strip()
        self.penyimpanan_gb = penyimpanan_gb

    # [OOP: Enkapsulasi] Getter publik untuk mengakses merek secara terkontrol
    @property
    def merek(self) -> str:
        return self._merek

    # [OOP: Enkapsulasi] Getter publik untuk mengakses tipe secara terkontrol
    @property
    def tipe(self) -> str:
        return self._tipe

    # [OOP: Enkapsulasi] Getter publik untuk mengakses kategori yang sudah dinormalisasi
    @property
    def kategori(self) -> str:
        return self._kategori

    # [OOP: Enkapsulasi] Getter untuk membaca harga laptop
    @property
    def harga(self) -> float:
        return self._harga

    # [OOP: Enkapsulasi] Setter & validasi: mencegah pengisian harga negatif
    @harga.setter
    def harga(self, nilai: float) -> None:
        if nilai < 0:
            raise ValueError("Harga laptop tidak boleh negatif.")
        self._harga = float(nilai)

    # [OOP: Enkapsulasi] Getter untuk membaca jumlah stok tersedia
    @property
    def stok(self) -> int:
        return self._stok

    # [OOP: Enkapsulasi] Setter & validasi: mencegah stok bernilai negatif
    @stok.setter
    def stok(self, nilai: int) -> None:
        if nilai < 0:
            raise ValueError("Stok laptop tidak boleh negatif.")
        self._stok = int(nilai)

    # [OOP: Enkapsulasi] Getter untuk membaca kapasitas RAM (GB)
    @property
    def ram_gb(self) -> int:
        return self._ram_gb

    # [OOP: Enkapsulasi] Setter & validasi: memastikan kapasitas RAM lebih dari 0 GB
    @ram_gb.setter
    def ram_gb(self, nilai: int) -> None:
        if nilai <= 0:
            raise ValueError("Kapasitas RAM harus lebih dari 0 GB.")
        self._ram_gb = int(nilai)

    # [OOP: Enkapsulasi] Getter untuk membaca spesifikasi prosesor
    @property
    def prosesor(self) -> str:
        return self._prosesor

    # [OOP: Enkapsulasi] Getter untuk membaca kapasitas penyimpanan SSD (GB)
    @property
    def penyimpanan_gb(self) -> int:
        return self._penyimpanan_gb

    # [OOP: Enkapsulasi] Setter & validasi: memastikan kapasitas penyimpanan lebih dari 0 GB
    @penyimpanan_gb.setter
    def penyimpanan_gb(self, nilai: int) -> None:
        if nilai <= 0:
            raise ValueError("Kapasitas penyimpanan harus lebih dari 0 GB.")
        self._penyimpanan_gb = int(nilai)

    # [SOLID - SRP & LSP/DIP] Menyediakan status ketersediaan stok yang dipakai oleh filter & transaksi
    def tersedia(self) -> bool:
        """Mengembalikan True jika stok laptop lebih dari 0."""
        return self._stok > 0

    # [OOP: Enkapsulasi] & [SOLID - SRP] Mengubah _stok secara terkontrol melalui validasi transaksi
    def kurangi_stok(self, jumlah: int) -> tuple[bool, str]:
        """Mengurangi stok laptop jika jumlah valid dan stok mencukupi."""
        # Validasi jumlah unit pembelian harus positif
        if jumlah <= 0:
            return False, "Jumlah pembelian harus lebih dari 0."
        # Validasi ketersediaan stok sebelum pengurangan
        if not self.tersedia():
            return False, f"Stok {self._merek} {self._tipe} sedang kosong."
        # Validasi agar pembelian tidak melebihi stok yang ada
        if jumlah > self._stok:
            return (
                False,
                f"Stok {self._merek} {self._tipe} tidak mencukupi (tersisa {self._stok} unit).",
            )
        # Pembaruan keadaan internal objek (_stok) dan perhitungan total harga transaksi
        self._stok -= int(jumlah)
        total = self._harga * int(jumlah)
        return (
            True,
            f"Transaksi berhasil: {jumlah}x {self._merek} {self._tipe} "
            f"(Total: Rp {total:,.0f}). Sisa stok: {self._stok} unit.",
        )

    # [SOLID - SRP] Memformat informasi objek Laptop untuk keperluan tampilan CLI
    def tampilkan_info(self, nomor: int | None = None) -> str:
        """Mengembalikan format string informasi laptop untuk ditampilkan di CLI."""
        awalan = f"No. {nomor}\n" if nomor is not None else ""
        return (
            f"{awalan}[{self._merek} - {self._tipe}]\n"
            f"  Kategori    : {self._kategori.capitalize()}\n"
            f"  Prosesor    : {self._prosesor}\n"
            f"  RAM         : {self._ram_gb} GB\n"
            f"  Penyimpanan : {self._penyimpanan_gb} GB SSD\n"
            f"  Harga       : Rp {self._harga:,.0f}\n"
            f"  Stok        : {self._stok} unit"
        )
