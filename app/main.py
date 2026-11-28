# Mengimpor StaticFiles untuk menyajikan file frontend melalui FastAPI
from fastapi.staticfiles import StaticFiles

# Middleware untuk mengatur akses komunikasi antara frontend dan backend
from fastapi.middleware.cors import CORSMiddleware

# Mengimpor uuid4 untuk membuat ID unik pada setiap rencana hidrasi
from uuid import uuid4

# Mengimpor FastAPI dan HTTPException dari library fastapi
from fastapi import FastAPI, HTTPException

# Mengimpor BaseModel dan Field untuk validasi data API
from pydantic import BaseModel, Field

# Mengimpor Literal untuk membatasi pilihan aktivitas
from typing import Literal

# Mengimpor class kalkulator OOP
from app.kalkulator import PenambahAktivitas, PenambahSuhu

# Mengimpor class Pengguna dan RencanaHidrasi dari models.py
from app.models import Pengguna, RencanaHidrasi

# Mengimpor Request untuk menangani permintaan HTTP
from fastapi import Request

# Mengimpor JSONResponse untuk mengirim respons kesalahan dalam format JSON
from fastapi.responses import JSONResponse

# Membuat objek aplikasi FastAPI
app = FastAPI(
    title="HidrasiKu API",
    description="API untuk menghitung kebutuhan dan jadwal minum air harian.",
    version="1.0.0"
)

# ==========================================
# KONFIGURASI CORS (CROSS-ORIGIN RESOURCE SHARING)
# ==========================================

# Mengizinkan frontend mengakses REST API HidrasiKu
app.add_middleware(
    CORSMiddleware,

    # Daftar alamat frontend yang diizinkan
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],

    # Tidak menggunakan autentikasi berbasis cookie
    allow_credentials=False,

    # Mengizinkan seluruh metode HTTP seperti GET dan POST
    allow_methods=["*"],

    # Mengizinkan seluruh header HTTP
    allow_headers=["*"],
)

# ==========================================
# KONFIGURASI STATIC FILES FRONTEND
# ==========================================

# Menyajikan file HTML, CSS, dan JavaScript
# agar frontend dapat diakses melalui FastAPI
app.mount(
    "/frontend",
    StaticFiles(directory="frontend", html=True),
    name="frontend"
)

# Global handler untuk menangani kesalahan internal server
@app.exception_handler(Exception)
async def menangani_error_internal(
    request: Request,
    exc: Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "pesan": "Terjadi kesalahan internal pada server.",
            "status": "Internal Server Error"
        }
    )

# Penyimpanan sementara rencana hidrasi menggunakan Dictionary
rencana_tersimpan = {}

# ==========================================
# MODEL REQUEST API
# ==========================================

# Model untuk menerima data request API
class RencanaHidrasiRequest(BaseModel):
    nama: str = Field(..., min_length=1, max_length=100)
    berat_badan: float = Field(..., gt=0, le=300)
    aktivitas: Literal["rendah", "sedang", "tinggi"]
    suhu: float = Field(..., ge=0, le=60)
    jam_bangun: str
    jam_tidur: str

# Model untuk menerima request pencatatan minum air
class MinumRequest(BaseModel):
    id_rencana: str = Field(..., min_length=1)

# ==========================================
# ENDPOINT HALAMAN UTAMA
# ==========================================

# Membuat endpoint halaman utama
@app.get("/")
def halaman_utama():
    return {
        "pesan": "Selamat datang di HidrasiKu API!",
        "status": "berhasil"
    }


# Endpoint untuk membuat rencana hidrasi baru
@app.post("/api/hidrasi/rencana")
def buat_rencana_hidrasi(data: RencanaHidrasiRequest):

    try:
        # Membuat objek pengguna berdasarkan data request
        pengguna = Pengguna(
            nama=data.nama,
            berat_badan=data.berat_badan,
            aktivitas=data.aktivitas,
            suhu=data.suhu
        )

        # Menghitung total kebutuhan air harian
        total_kebutuhan = hitung_total_kebutuhan(
            data.berat_badan,
            data.aktivitas,
            data.suhu
        )

        # Menghitung jumlah gelas yang dibutuhkan
        jumlah_gelas = hitung_jumlah_gelas(total_kebutuhan)

        # Membuat jadwal minum berdasarkan jam bangun dan tidur
        jadwal = buat_jadwal(
            jumlah_gelas,
            data.jam_bangun,
            data.jam_tidur
        )

        # Membuat objek rencana hidrasi menggunakan class OOP
        rencana = RencanaHidrasi(
            pengguna,
            total_kebutuhan,
            jumlah_gelas
        )

        # Membuat ID unik untuk rencana hidrasi
        id_rencana = uuid4().hex

        # Menyimpan rencana ke dalam Dictionary
        rencana_tersimpan[id_rencana] = {
            "pengguna": pengguna,
            "rencana": rencana,
            "jadwal": jadwal
        }

        # Mengembalikan hasil perhitungan kepada pengguna
        return {
            "pesan": "Rencana hidrasi berhasil dibuat!",
            "id_rencana": id_rencana,
            "nama": pengguna.nama,
            "target_air_ml": rencana.target_ml,
            "jumlah_gelas": rencana.jumlah_gelas,
            "kapasitas_gelas_ml": 250,
            "jadwal_minum": jadwal
        }

    except ValueError as error:
        # Menangani kesalahan input atau perhitungan
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# Endpoint untuk melihat detail rencana hidrasi berdasarkan ID
@app.get("/api/hidrasi/rencana/{id_rencana}")
def lihat_rencana_hidrasi(id_rencana: str):

    # Memeriksa apakah ID rencana tersedia
    if id_rencana not in rencana_tersimpan:
        raise HTTPException(
            status_code=404,
            detail="Rencana hidrasi tidak ditemukan."
        )

    # Mengambil data rencana dari Dictionary
    data = rencana_tersimpan[id_rencana]

    pengguna = data["pengguna"]
    rencana = data["rencana"]
    jadwal = data["jadwal"]

    # Mengembalikan detail rencana hidrasi
    return {
        "id_rencana": id_rencana,
        "nama": pengguna.nama,
        "target_air_ml": rencana.target_ml,
        "jumlah_gelas": rencana.jumlah_gelas,
        "gelas_diminum": rencana.gelas_diminum,
        "jadwal_minum": jadwal
    }


# Endpoint untuk mencatat gelas air yang sudah diminum
@app.post("/api/hidrasi/minum")
def catat_minum(data: MinumRequest):

    # Memeriksa apakah ID rencana tersedia
    if data.id_rencana not in rencana_tersimpan:
        raise HTTPException(
            status_code=404,
            detail="Rencana hidrasi tidak ditemukan."
        )

    # Mengambil data rencana hidrasi
    data_rencana = rencana_tersimpan[data.id_rencana]

    rencana = data_rencana["rencana"]
    jadwal = data_rencana["jadwal"]

    # Memeriksa apakah seluruh gelas sudah diminum
    if rencana.gelas_diminum >= rencana.jumlah_gelas:
        raise HTTPException(
            status_code=400,
            detail="Semua gelas sudah diminum."
        )

    # Menandai satu gelas sebagai sudah diminum
    pesan = rencana.tandai_diminum()

    # Mengambil nomor gelas yang baru saja diminum
    nomor_gelas = rencana.gelas_diminum

    # Memperbarui status pada jadwal minum
    jadwal[nomor_gelas - 1]["status"] = "sudah diminum"

    # Mengembalikan informasi progres minum
    return {
        "pesan": pesan,
        "id_rencana": data.id_rencana,
        "gelas_diminum": rencana.gelas_diminum,
        "total_gelas": rencana.jumlah_gelas,
        "sisa_gelas": (
            rencana.jumlah_gelas - rencana.gelas_diminum
        ),
        "jadwal_minum": jadwal
    }

# ==========================================
# FUNGSI PERHITUNGAN KEBUTUHAN AIR
# ==========================================

# Fungsi untuk menghitung kebutuhan air dasar
def hitung_kebutuhan_dasar(berat_badan: float) -> int:
    if berat_badan <= 0:
        raise ValueError("Berat badan harus lebih dari 0 kg.")

    kebutuhan_air = berat_badan * 35
    return int(kebutuhan_air)


# Fungsi tambahan aktivitas menggunakan class OOP
def hitung_tambahan_aktivitas(aktivitas: str) -> int:
    kalkulator = PenambahAktivitas(aktivitas)
    return kalkulator.hitung_tambahan()


# Fungsi tambahan suhu menggunakan class OOP
def hitung_tambahan_suhu(suhu: float) -> int:
    kalkulator = PenambahSuhu(suhu)
    return kalkulator.hitung_tambahan()


# Fungsi untuk menghitung total kebutuhan air harian
def hitung_total_kebutuhan(
    berat_badan: float,
    aktivitas: str,
    suhu: float
) -> int:
    kebutuhan_dasar = hitung_kebutuhan_dasar(berat_badan)
    tambahan_aktivitas = hitung_tambahan_aktivitas(aktivitas)
    tambahan_suhu = hitung_tambahan_suhu(suhu)

    total_kebutuhan = (
        kebutuhan_dasar
        + tambahan_aktivitas
        + tambahan_suhu
    )

    return total_kebutuhan


# ==========================================
# FUNGSI PERHITUNGAN JUMLAH GELAS
# ==========================================

import math


# Fungsi untuk menghitung jumlah gelas air
def hitung_jumlah_gelas(total_kebutuhan: int) -> int:
    kapasitas_gelas = 250
    jumlah_gelas = math.ceil(total_kebutuhan / kapasitas_gelas)

    return jumlah_gelas


# ==========================================
# FUNGSI PEMBUATAN JADWAL MINUM
# ==========================================

from datetime import datetime, timedelta


# Fungsi untuk membuat jadwal minum dengan validasi
def buat_jadwal(
    jumlah_gelas: int,
    jam_bangun: str,
    jam_tidur: str
) -> list:
    if jumlah_gelas <= 0:
        raise ValueError("Jumlah gelas harus lebih dari 0.")

    format_waktu = "%H:%M"

    try:
        waktu_bangun = datetime.strptime(jam_bangun, format_waktu)
        waktu_tidur = datetime.strptime(jam_tidur, format_waktu)
    except ValueError:
        raise ValueError("Format waktu harus HH:MM.")

    if waktu_tidur <= waktu_bangun:
        raise ValueError("Jam tidur harus setelah jam bangun.")

    durasi_aktif = (
        waktu_tidur - waktu_bangun
    ).total_seconds() / 60

    interval = durasi_aktif / jumlah_gelas

    jadwal = []

    for nomor in range(jumlah_gelas):
        waktu_minum = waktu_bangun + timedelta(
            minutes=interval * nomor
        )

        jadwal.append({
            "gelas": nomor + 1,
            "waktu": waktu_minum.strftime(format_waktu),
            "status": "belum diminum"
        })

    return jadwal


# Endpoint untuk melihat progres hidrasi pengguna
@app.get("/api/hidrasi/progress/{id_rencana}")
def lihat_progress_hidrasi(id_rencana: str):

    # Memeriksa apakah ID rencana tersedia
    if id_rencana not in rencana_tersimpan:
        raise HTTPException(
            status_code=404,
            detail="Rencana hidrasi tidak ditemukan."
        )

    # Mengambil data rencana hidrasi
    data = rencana_tersimpan[id_rencana]
    rencana = data["rencana"]

    # Menghitung progres minum dalam persentase
    persentase = (
        rencana.gelas_diminum / rencana.jumlah_gelas
    ) * 100

    # Menghitung jumlah gelas yang tersisa
    sisa_gelas = (
        rencana.jumlah_gelas - rencana.gelas_diminum
    )

    # Mengembalikan informasi progres hidrasi
    return {
        "id_rencana": id_rencana,
        "target_air_ml": rencana.target_ml,
        "total_gelas": rencana.jumlah_gelas,
        "gelas_diminum": rencana.gelas_diminum,
        "sisa_gelas": sisa_gelas,
        "persentase_progres": round(persentase, 2),
        "status": (
            "target tercapai"
            if sisa_gelas == 0
            else "sedang berjalan"
        )
    }

