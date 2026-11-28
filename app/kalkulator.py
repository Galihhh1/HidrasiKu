# Class induk untuk perhitungan tambahan kebutuhan air
class PenambahKebutuhan:
    def hitung_tambahan(self) -> int:
        return 0


# Class turunan untuk menghitung tambahan berdasarkan aktivitas
class PenambahAktivitas(PenambahKebutuhan):
    def __init__(self, aktivitas: str):
        self.aktivitas = aktivitas

    def hitung_tambahan(self) -> int:
        if self.aktivitas == "rendah":
            return 0
        elif self.aktivitas == "sedang":
            return 500
        elif self.aktivitas == "tinggi":
            return 1000
        else:
           raise ValueError("Aktivitas harus rendah, sedang, atau tinggi.")



# Class turunan untuk menghitung tambahan berdasarkan suhu
class PenambahSuhu(PenambahKebutuhan):

    def __init__(self, suhu: float):
        if suhu < 0 or suhu > 60:
            raise ValueError(
                "Suhu harus berada antara 0 sampai 60 derajat Celsius."
            )

        self.suhu = suhu

    def hitung_tambahan(self) -> int:
        if self.suhu < 25:
            return 0
        elif self.suhu <= 30:
            return 250
        elif self.suhu <= 35:
            return 500
        else:
            return 750


# Fungsi untuk menerapkan konsep Polymorphism

def hitung_tambahan(self) -> int:
    if self.aktivitas == "rendah":
        return 0
    elif self.aktivitas == "sedang":
        return 500
    elif self.aktivitas == "tinggi":
        return 1000
    else:
        raise ValueError(
            "Aktivitas harus rendah, sedang, atau tinggi."
        )



# Menguji Polymorphism menggunakan perulangan
def hitung_semua_tambahan(daftar_objek: list) -> list:
    hasil = []

    for objek in daftar_objek:
        hasil.append(objek.hitung_tambahan())

    return hasil
