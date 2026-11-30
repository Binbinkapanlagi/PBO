class Pelanggan:
    """Class untuk mengelola data preferensi pembeli yang dilayani oleh staf toko."""

    def __init__(self, nama: str, budget_maksimal: float, kebutuhan: str):
        self.nama = nama.strip() if nama and nama.strip() else "Pelanggan Umum"
        self.budget_maksimal = float(budget_maksimal)
        self.kebutuhan = kebutuhan.lower().strip()

    def tampilkan_preferensi(self):
        """Menampilkan ringkasan data preferensi pembeli."""
        print("\n--- Data Preferensi Pembeli ---")
        print(f"Nama Pelanggan  : {self.nama}")
        print(f"Budget Maksimal : Rp {self.budget_maksimal:,.0f}")
        print(f"Kebutuhan Utama : {self.kebutuhan.capitalize()}")
        print("-" * 35)
