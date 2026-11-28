import unittest

from app.models import Pengguna, RencanaHidrasi


class TestModelHidrasi(unittest.TestCase):

    def setUp(self):
        self.pengguna = Pengguna(
            nama="Galih",
            berat_badan=70,
            aktivitas="sedang",
            suhu=33
        )

        self.rencana = RencanaHidrasi(
            pengguna=self.pengguna,
            target_ml=3450,
            jumlah_gelas=14
        )

    def test_target_hidrasi(self):
        self.assertEqual(self.rencana.target_ml, 3450)

    def test_jumlah_gelas(self):
        self.assertEqual(self.rencana.jumlah_gelas, 14)

    def test_awal_gelas_diminum(self):
        self.assertEqual(self.rencana.gelas_diminum, 0)

    def test_tandai_diminum(self):
        self.rencana.tandai_diminum()
        self.assertEqual(self.rencana.gelas_diminum, 1)

    def test_encapsulation(self):
        self.rencana.__target_ml = 500

        # Nilai internal tidak berubah
        self.assertEqual(self.rencana.target_ml, 3450)


if __name__ == "__main__":
    unittest.main()
