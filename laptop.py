class Laptop:
    """Class untuk merepresentasikan entitas barang/laptop di toko."""

    def __init__(self, merk: str, tipe: str, kategori: str, harga: float, stok: int):
        self.merk = merk.strip()
        self.tipe = tipe.strip()
        self.kategori = kategori.lower().strip()
        self.harga = harga
        self.stok = stok

    @property
    def harga(self) -> float:
        return self._harga

    @harga.setter
    def harga(self, nilai: float):
        if nilai < 0:
            raise ValueError("Harga laptop tidak boleh negatif.")
        self._harga = float(nilai)

    @property
    def stok(self) -> int:
        return self._stok

    @stok.setter
    def stok(self, nilai: int):
        if nilai < 0:
            raise ValueError("Stok laptop tidak boleh negatif.")
        self._stok = int(nilai)

    def tersedia(self) -> bool:
        """Memeriksa apakah laptop masih memiliki stok."""
        return self._stok > 0

    def tampilkan_info(self):
        """Menampilkan detail spesifikasi dan informasi laptop."""
        print(f"[{self.merk.upper()} - {self.tipe}]")
        print(f"   Kategori : {self.kategori.capitalize()}")
        print(f"   Harga    : Rp {self._harga:,.0f}")
        print(f"   Stok     : {self._stok} unit")
        print("-" * 40)

    def kurangi_stok(self, jumlah: int = 1) -> bool:
        """Mengurangi stok jika laptop terjual."""
        if jumlah <= 0:
            return False
        if self._stok >= jumlah:
            self._stok -= jumlah
            return True
        return False
