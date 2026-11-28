import unittest

from app.kalkulator import (
    PenambahAktivitas,
    PenambahSuhu,
    hitung_semua_tambahan,
)


class TestKalkulatorHidrasi(unittest.TestCase):

    def test_aktivitas_rendah(self):
        kalkulator = PenambahAktivitas("rendah")
        self.assertEqual(kalkulator.hitung_tambahan(), 0)

    def test_aktivitas_sedang(self):
        kalkulator = PenambahAktivitas("sedang")
        self.assertEqual(kalkulator.hitung_tambahan(), 500)

    def test_aktivitas_tinggi(self):
        kalkulator = PenambahAktivitas("tinggi")
        self.assertEqual(kalkulator.hitung_tambahan(), 1000)

    def test_suhu_33_derajat(self):
        kalkulator = PenambahSuhu(33)
        self.assertEqual(kalkulator.hitung_tambahan(), 500)

    def test_polymorphism(self):
        daftar = [
            PenambahAktivitas("sedang"),
            PenambahSuhu(33),
        ]

        hasil = hitung_semua_tambahan(daftar)

        self.assertEqual(hasil, [500, 500])


if __name__ == "__main__":
    unittest.main()
