# Class Pengguna untuk menyimpan data pengguna HidrasiKu
class Pengguna:
    def __init__(
        self,
        nama: str,
        berat_badan: float,
        aktivitas: str,
        suhu: float
    ):
        self.nama = nama
        self.berat_badan = berat_badan
        self.aktivitas = aktivitas
        self.suhu = suhu


# Class RencanaHidrasi untuk menyimpan rencana minum
class RencanaHidrasi:
    def __init__(self, pengguna, target_ml: int, jumlah_gelas: int):
        self.pengguna = pengguna
        self.target_ml = target_ml
        self.jumlah_gelas = jumlah_gelas
        self.gelas_diminum = 0

    def tandai_diminum(self):
        if self.gelas_diminum < self.jumlah_gelas:
            self.gelas_diminum += 1
            return "Berhasil! Gelas sudah ditandai diminum."

        return "Semua gelas sudah diminum."


# Class RencanaHidrasi dengan konsep Encapsulation
class RencanaHidrasi:
    def __init__(self, pengguna, target_ml: int, jumlah_gelas: int):
        self.pengguna = pengguna
        self.__target_ml = target_ml
        self.__jumlah_gelas = jumlah_gelas
        self.__gelas_diminum = 0

    @property
    def target_ml(self):
        return self.__target_ml

    @property
    def jumlah_gelas(self):
        return self.__jumlah_gelas

    @property
    def gelas_diminum(self):
        return self.__gelas_diminum

    def tandai_diminum(self):
        if self.__gelas_diminum < self.__jumlah_gelas:
            self.__gelas_diminum += 1
            return "Berhasil! Gelas sudah ditandai diminum."

        return "Semua gelas sudah diminum."
