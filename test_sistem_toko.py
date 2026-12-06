"""Pengujian otomatis Milestone 3 (Kelompok 4).

Letakkan di folder yang sama dengan main.py, laptop.py, pelanggan.py, sistem_toko.py.
Jalankan:  python -m unittest -v test_sistem_toko
"""
import unittest

from laptop import Laptop
from main import inisialisasi_data_toko
from pelanggan import Pelanggan
from sistem_toko import (
    FilterKategori,
    FilterMerk,
    KriteriaFilter,
    SistemToko,
)


def nama(daftar):
    return [f"{l.merek} {l.tipe}" for l in daftar]


class FilterHargaDiAtas(KriteriaFilter):
    """Filter baru yang hanya ditambahkan lewat subclass (bukti OCP)."""

    def __init__(self, batas):
        self.batas = batas

    def cocok(self, laptop, pelanggan):
        return laptop.harga > self.batas


class TestMilestone3(unittest.TestCase):
    def setUp(self):
        self.toko = inisialisasi_data_toko()  # 32 laptop awal, segar untuk tiap tes
        self.andi = Pelanggan("Andi", 25_000_000, "gaming", 16, "core i7", 512)

    # ---------- fungsional ----------
    def test_T01_rekomendasi_normal(self):
        self.assertEqual(
            nama(self.toko.cari_rekomendasi(self.andi)),
            ["MSI Cyborg 15", "Asus TUF Gaming F15", "HP Victus 16"],
        )

    def test_T02_stok_habis_tidak_direkomendasikan_dan_ada_alternatif(self):
        siti = Pelanggan("Siti", 25_000_000, "gaming", 16, "core i7", 1024)
        self.assertEqual(self.toko.cari_rekomendasi(siti), [])
        self.assertEqual(
            nama(self.toko.cari_alternatif_termurah()),
            ["Asus Vivobook Go 14", "HP 14s DQ5", "Lenovo IdeaPad Slim 3"],
        )

    def test_T03_transaksi_berhasil_mengurangi_stok(self):
        berhasil, pesan = self.toko.proses_transaksi(32, 2)
        self.assertTrue(berhasil)
        self.assertIn("Rp 49,000,000", pesan)
        self.assertEqual(self.toko.daftar_laptop[31].stok, 0)

    def test_T04_transaksi_ditolak_stok_kosong(self):
        berhasil, pesan = self.toko.proses_transaksi(18, 1)
        self.assertFalse(berhasil)
        self.assertIn("kosong", pesan)

    def test_T05_jumlah_melebihi_stok_ditolak_dan_stok_tetap(self):
        berhasil, pesan = self.toko.proses_transaksi(1, 6)
        self.assertFalse(berhasil)
        self.assertIn("tidak mencukupi", pesan)
        self.assertEqual(self.toko.daftar_laptop[0].stok, 5)

    def test_T06_jumlah_nol_atau_negatif_ditolak(self):
        for jumlah in (0, -3):
            with self.subTest(jumlah=jumlah):
                berhasil, _ = self.toko.proses_transaksi(1, jumlah)
                self.assertFalse(berhasil)
        self.assertEqual(self.toko.daftar_laptop[0].stok, 5)

    def test_T07_nomor_laptop_tidak_valid_ditolak(self):
        for nomor in (0, -1, 33):
            with self.subTest(nomor=nomor):
                berhasil, pesan = self.toko.proses_transaksi(nomor, 1)
                self.assertFalse(berhasil)
                self.assertEqual(pesan, "Nomor laptop tidak valid.")

    # ---------- validasi dan batas ----------
    def test_T08_validasi_pelanggan(self):
        dasar = dict(nama="Budi", budget_maksimal=1, kebutuhan="office",
                     ram_minimal=8, prosesor_target="core i3", penyimpanan_minimal=256)
        kasus = [("nama", " "), ("budget_maksimal", 0), ("budget_maksimal", -5),
                 ("kebutuhan", ""), ("ram_minimal", 0), ("prosesor_target", " "),
                 ("penyimpanan_minimal", -1)]
        for kunci, nilai in kasus:
            with self.subTest(kunci=kunci, nilai=nilai):
                with self.assertRaises(ValueError):
                    Pelanggan(**{**dasar, kunci: nilai})

    def test_T09_validasi_laptop(self):
        kasus = [dict(harga=-1, stok=1), dict(harga=1, stok=-1),
                 dict(harga=1, stok=1, ram_gb=0), dict(harga=1, stok=1, penyimpanan_gb=0)]
        for argumen in kasus:
            with self.subTest(argumen=argumen):
                with self.assertRaises(ValueError):
                    Laptop("A", "B", "office", **argumen)

    def test_T10_normalisasi_huruf_dan_spasi(self):
        b = Pelanggan("Andi", 25_000_000, "  GAMING ", 16, "  CORE I7 ", 512)
        self.assertEqual(nama(self.toko.cari_rekomendasi(self.andi)),
                         nama(self.toko.cari_rekomendasi(b)))
        self.assertEqual(len(self.toko.cari_rekomendasi(b)), 3)

    def test_T11_batas_budget_tepat_sama_dengan_harga(self):
        pas = Pelanggan("Dewi", 6_500_000, "office", 8, "ryzen 3", 512)
        kurang = Pelanggan("Dewi", 6_499_999, "office", 8, "ryzen 3", 512)
        self.assertEqual(nama(self.toko.cari_rekomendasi(pas)), ["Asus Vivobook Go 14"])
        self.assertEqual(self.toko.cari_rekomendasi(kurang), [])

    # ---------- OOP dan batasan ----------
    def test_T12_filter_diganti_lewat_konstruktor_ocp(self):
        data = self.toko.daftar_laptop
        asus = SistemToko(data, [FilterMerk("  asus ")]).cari_rekomendasi(self.andi)
        self.assertEqual(len(asus), 8)
        self.assertTrue(all(l.merek == "Asus" for l in asus))
        baru = SistemToko(data, [FilterKategori(), FilterHargaDiAtas(13_000_000)]).cari_rekomendasi(self.andi)
        self.assertTrue(baru)
        self.assertTrue(all(l.kategori == "gaming" and l.harga > 13_000_000 for l in baru))

    def test_T13_abstraksi_dan_enkapsulasi(self):
        with self.assertRaises(TypeError):
            KriteriaFilter()
        with self.assertRaises(AttributeError):
            self.andi.budget_maksimal = 99
        self.toko.daftar_laptop.append(self.toko.daftar_laptop[0])  # hanya salinan
        self.assertEqual(len(self.toko.daftar_laptop), 32)

    def test_T14_batasan_stok_tidak_tersimpan_antar_sesi(self):
        self.toko.proses_transaksi(32, 2)
        toko_baru = inisialisasi_data_toko()  # simulasi menutup lalu membuka program
        self.assertEqual(toko_baru.daftar_laptop[31].stok, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
