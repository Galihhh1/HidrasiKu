# 💧 HidrasiKu

**HidrasiKu** adalah aplikasi web berbasis Python yang membantu pengguna menghitung kebutuhan hidrasi harian berdasarkan berat badan, tingkat aktivitas, dan suhu lingkungan. Aplikasi ini dilengkapi dengan REST API menggunakan FastAPI serta antarmuka web interaktif untuk menampilkan jadwal minum dan memantau progres konsumsi air.

## 🎯 Tujuan Proyek

Membantu pengguna merencanakan konsumsi air harian secara lebih teratur melalui perhitungan kebutuhan hidrasi dan jadwal minum yang terstruktur.

## ✨ Fitur Utama

- Menghitung kebutuhan hidrasi harian.
- Menentukan jumlah gelas air yang perlu diminum.
- Membuat jadwal minum berdasarkan jam bangun dan tidur.
- Mencatat jumlah gelas yang sudah diminum.
- Memantau progres hidrasi harian.
- Menyediakan dashboard web yang responsif.
- Menyediakan REST API dengan dokumentasi Swagger UI.
- Mendukung deployment menggunakan Docker.

## 🛠️ Teknologi

**Backend:**
- Python 3.10
- FastAPI
- Pydantic
- Uvicorn

**Frontend:**
- HTML5
- CSS3
- JavaScript
- Bootstrap 5
- Bootstrap Icons

**Tools dan Deployment:**
- Docker
- Git dan GitHub

## 🛠️ Teknologi

- Python 3.10
- FastAPI
- Pydantic
- Uvicorn
- Docker
- Git dan GitHub


## 🚀 Instalasi dan Menjalankan Aplikasi

### 1. Clone Repository

```bash
git clone https://github.com/Galihhh1/HidrasiKu.git
cd HidrasiKu
```

### 2. Buat Virtual Environment

```bash
python -m venv venv
```

### 3. Aktifkan Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Jalankan Aplikasi

```bash
python -m uvicorn app.main:app --reload
```

### 6. Buka Dokumentasi API

Akses melalui browser:

http://127.0.0.1:8000/docs


## 📡 Dokumentasi Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/` | Menampilkan informasi aplikasi |
| POST | `/api/hidrasi/rencana` | Membuat rencana hidrasi |
| GET | `/api/hidrasi/rencana/{id_rencana}` | Melihat detail rencana hidrasi |
| POST | `/api/hidrasi/minum` | Mencatat gelas air yang diminum |
| GET | `/api/hidrasi/progress/{id_rencana}` | Melihat progres konsumsi air |

### Contoh Request Membuat Rencana

Endpoint:

`POST /api/hidrasi/rencana`

Request Body:

```json
{
  "nama": "Galih",
  "berat_badan": 70,
  "aktivitas": "sedang",
  "suhu": 33,
  "jam_bangun": "06:00",
  "jam_tidur": "22:00"
}
```

### Contoh Hasil Perhitungan

- Kebutuhan dasar: 2.450 ml
- Tambahan aktivitas: 500 ml
- Tambahan suhu: 500 ml
- Total kebutuhan: 3.450 ml
- Jumlah gelas: 14 gelas (250 ml per gelas)

## 🐳 Menjalankan dengan Docker

HidrasiKu dapat dijalankan menggunakan Docker sehingga backend dan frontend dapat diakses melalui satu container.

### 1. Build Docker Image

```bash
docker build -t hidrasiku .
```

### 2. Jalankan Container

```bash
docker run -d --name hidrasiku-container -p 8000:8000 hidrasiku
```

### 3. Akses Aplikasi

Setelah container berhasil berjalan, aplikasi dapat diakses melalui:

- **Dashboard HidrasiKu:** http://localhost:8000/frontend/
- **Dokumentasi REST API (Swagger UI):** http://localhost:8000/docs

### 4. Melihat Container yang Berjalan

```bash
docker ps
```

### 5. Melihat Log Container

```bash
docker logs --tail 30 hidrasiku-container
```

### 6. Menghentikan Container

```bash
docker stop hidrasiku-container
```

### 7. Menghapus Container

```bash
docker rm hidrasiku-container
```
## 🧪 Pengujian Otomatis (Unit Testing)

HidrasiKu dilengkapi dengan pengujian otomatis menggunakan modul `unittest` bawaan Python.

Pengujian dilakukan untuk memastikan fungsi kalkulasi dan model hidrasi berjalan sesuai dengan yang diharapkan.

### Menjalankan Pengujian

Jalankan perintah berikut dari direktori utama proyek:

```bash
python -m unittest discover -s tests -v
```

### Hasil Pengujian

Pengujian mencakup:
- Perhitungan tambahan kebutuhan hidrasi berdasarkan aktivitas.
- Perhitungan tambahan kebutuhan hidrasi berdasarkan suhu.
- Penerapan polymorphism pada kalkulator hidrasi.
- Pemeriksaan target dan jumlah gelas hidrasi.
- Pencatatan gelas air yang telah diminum.
- Pemeriksaan encapsulation pada model rencana hidrasi.

**Hasil pengujian:** 10 dari 10 test berhasil dijalankan (`OK`).

## ⚠️ Catatan

HidrasiKu merupakan proyek pembelajaran pemrograman dan demonstrasi REST API. Perhitungan kebutuhan hidrasi menggunakan rumus sederhana sebagai estimasi, bukan pengganti saran medis.
