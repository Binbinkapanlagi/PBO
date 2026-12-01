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
        self._merek = merek.strip()
        self._tipe = tipe.strip()
        self._kategori = kategori.lower().strip()
        self.harga = harga
        self.stok = stok
        self.ram_gb = ram_gb
        self._prosesor = prosesor.strip()
        self.penyimpanan_gb = penyimpanan_gb

    @property
    def merek(self) -> str:
        return self._merek

    @property
    def tipe(self) -> str:
        return self._tipe

    @property
    def kategori(self) -> str:
        return self._kategori

    @property
    def harga(self) -> float:
        return self._harga

    @harga.setter
    def harga(self, nilai: float) -> None:
        if nilai < 0:
            raise ValueError("Harga laptop tidak boleh negatif.")
        self._harga = float(nilai)

    @property
    def stok(self) -> int:
        return self._stok

    @stok.setter
    def stok(self, nilai: int) -> None:
        if nilai < 0:
            raise ValueError("Stok laptop tidak boleh negatif.")
        self._stok = int(nilai)

    @property
    def ram_gb(self) -> int:
        return self._ram_gb

    @ram_gb.setter
    def ram_gb(self, nilai: int) -> None:
        if nilai <= 0:
            raise ValueError("Kapasitas RAM harus lebih dari 0 GB.")
        self._ram_gb = int(nilai)

    @property
    def prosesor(self) -> str:
        return self._prosesor

    @property
    def penyimpanan_gb(self) -> int:
        return self._penyimpanan_gb

    @penyimpanan_gb.setter
    def penyimpanan_gb(self, nilai: int) -> None:
        if nilai <= 0:
            raise ValueError("Kapasitas penyimpanan harus lebih dari 0 GB.")
        self._penyimpanan_gb = int(nilai)

    def tersedia(self) -> bool:
        """Mengembalikan True jika stok laptop lebih dari 0."""
        return self._stok > 0

    def kurangi_stok(self, jumlah: int) -> tuple[bool, str]:
        """Mengurangi stok laptop jika jumlah valid dan stok mencukupi."""
        if jumlah <= 0:
            return False, "Jumlah pembelian harus lebih dari 0."
        if not self.tersedia():
            return False, f"Stok {self._merek} {self._tipe} sedang kosong."
        if jumlah > self._stok:
            return (
                False,
                f"Stok {self._merek} {self._tipe} tidak mencukupi (tersisa {self._stok} unit).",
            )
        self._stok -= int(jumlah)
        total = self._harga * int(jumlah)
        return (
            True,
            f"Transaksi berhasil: {jumlah}x {self._merek} {self._tipe} "
            f"(Total: Rp {total:,.0f}). Sisa stok: {self._stok} unit.",
        )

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
