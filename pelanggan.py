class Pelanggan:
    """Merepresentasikan data preferensi pembeli yang dilayani di toko."""

    def __init__(
        self,
        nama: str,
        budget_maksimal: float,
        kebutuhan: str,
        ram_minimal: int,
        prosesor_target: str,
        penyimpanan_minimal: int,
    ) -> None:
        # Enkapsulasi: atribut dibuat protected (_) dan divalidasi dulu di constructor
        # supaya data objek selalu valid sejak awal dibuat
        nama_bersih = nama.strip()
        if not nama_bersih:
            raise ValueError("Nama pembeli tidak boleh kosong.")
        self._nama = nama_bersih

        if budget_maksimal <= 0:
            raise ValueError("Nominal budget harus lebih dari 0.")
        self._budget_maksimal = float(budget_maksimal)

        kebutuhan_bersih = kebutuhan.lower().strip()
        if not kebutuhan_bersih:
            raise ValueError("Kategori kebutuhan tidak boleh kosong.")
        self._kebutuhan = kebutuhan_bersih

        if ram_minimal <= 0:
            raise ValueError("Minimal RAM harus lebih dari 0 GB.")
        self._ram_minimal = int(ram_minimal)

        prosesor_bersih = prosesor_target.lower().strip()
        if not prosesor_bersih:
            raise ValueError("Preferensi prosesor tidak boleh kosong.")
        self._prosesor_target = prosesor_bersih

        if penyimpanan_minimal <= 0:
            raise ValueError("Minimal penyimpanan harus lebih dari 0 GB.")
        self._penyimpanan_minimal = int(penyimpanan_minimal)

    # Enkapsulasi: pakai @property biar atribut cuma bisa dibaca (read-only) dari luar class
    @property
    def nama(self) -> str:
        return self._nama

    @property
    def budget_maksimal(self) -> float:
        return self._budget_maksimal

    @property
    def kebutuhan(self) -> str:
        return self._kebutuhan

    @property
    def ram_minimal(self) -> int:
        return self._ram_minimal

    @property
    def prosesor_target(self) -> str:
        return self._prosesor_target

    @property
    def penyimpanan_minimal(self) -> int:
        return self._penyimpanan_minimal

    # SRP (Single Responsibility): class ini fokus ngurus data & ringkasan preferensi pelanggan aja
    def tampilkan_preferensi(self) -> str:
        """Mengembalikan ringkasan data preferensi pembeli."""
        return (
            "--- Data Preferensi Pembeli ---\n"
            f"Nama Pelanggan     : {self._nama}\n"
            f"Budget Maksimal    : Rp {self._budget_maksimal:,.0f}\n"
            f"Kebutuhan Utama    : {self._kebutuhan.capitalize()}\n"
            f"Minimal RAM        : {self._ram_minimal} GB\n"
            f"Prosesor           : {self._prosesor_target.title()}\n"
            f"Minimal Penyimpanan: {self._penyimpanan_minimal} GB"
        )
