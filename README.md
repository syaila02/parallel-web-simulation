# Parallel Web Simulation - UTS Komputasi Paralel dan Terdistribusi

## Identitas
- Nama: Syaila Zahwa
- NPM: 247006111180
- Kelas: G
- Mata Kuliah: Komputasi Paralel dan Terdistribusi
- Topik: Parallel Web Simulation

## Deskripsi
Program ini mensimulasikan pemrosesan request web secara paralel menggunakan dua paradigma:
1. Thread Pool untuk tahap simulasi request/I/O.
2. Process Pool untuk tahap pemrosesan data yang bersifat CPU-bound.

Program juga melakukan benchmark beberapa konfigurasi dan menyimpan hasilnya ke `benchmark_results.csv`.

## Parameter berdasarkan NPM
NPM: `247006111180`

- Dua digit terakhir: 80
  - Thread = 80 mod 4 + 2 = 2
- Dua digit tengah: 61
  - Process = 61 mod 3 + 2 = 3
- Tiga digit terakhir: 180
  - Data = 180 x 10 = 1800

Konfigurasi default:
- Threads = 2
- Processes = 3
- Data = 1800

Seed random menggunakan NPM agar hasil simulasi dapat direproduksi.

## Isi Folder
```text
parallel_web_simulation/
├── main.py
├── grafik.py
├── README.md
├── benchmark_results.csv
└── benchmark_charts.png
```

## Library yang Digunakan
Sebagian besar program menggunakan library bawaan Python:
- `random`
- `time`
- `math`
- `csv`
- `concurrent.futures`

Library eksternal:
- `matplotlib`

## Persiapan Environment

Disarankan menggunakan virtual environment (`.venv`) agar library project terpisah dari Python utama.

### Jika `.venv` sudah ada
Tidak perlu membuat atau memindahkan `.venv`. Cukup aktifkan `.venv` dari folder project.

PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

Command Prompt:
```cmd
.venv\Scripts\activate
```

### Jika `.venv` belum ada
```bash
python -m venv .venv
```

Kemudian aktifkan seperti perintah di atas.

### Install Matplotlib
Cek terlebih dahulu:
```bash
python -m pip show matplotlib
```

Jika informasi Matplotlib muncul, tidak perlu install ulang.

Jika belum ada:
```bash
python -m pip install matplotlib
```

## Menjalankan Program

Pastikan terminal berada di folder project dan `.venv` sudah aktif.

### 1. Jalankan benchmark
```bash
python main.py
```

Program akan menampilkan identitas, menghitung parameter berdasarkan NPM, menjalankan simulasi request, membandingkan konfigurasi sequential dan parallel, menjalankan beberapa eksperimen, lalu menyimpan hasil ke `benchmark_results.csv`.

### 2. Buat grafik
Setelah `main.py` selesai:
```bash
python grafik.py
```

`grafik.py` membaca `benchmark_results.csv` yang sudah dibuat oleh `main.py`, sehingga grafik menggunakan data benchmark yang sama dan tidak menjalankan benchmark ulang.

Output grafik:
```text
benchmark_charts.png
```

## Konfigurasi Eksperimen

| Konfigurasi | Threads | Processes | Data |
|---|---:|---:|---:|
| Data 600 | 2 | 3 | 600 |
| Data 1200 | 2 | 3 | 1200 |
| Data 1800 (Default) | 2 | 3 | 1800 |
| Thread 4 | 4 | 3 | 1800 |
| Thread 6 | 6 | 3 | 1800 |
| Process 6 | 2 | 6 | 1800 |

## Output
Program menghasilkan:
- waktu eksekusi
- speedup
- efficiency
- rata-rata response time
- minimum response time
- maksimum response time
- standar deviasi response time
- jumlah outlier

## Catatan `.venv` dan `__pycache__`
Folder berikut tidak perlu dimasukkan ke ZIP pengumpulan:
```text
.venv/
__pycache__/
```

`.venv` hanya digunakan sebagai environment Python lokal untuk menjalankan program. `__pycache__` merupakan cache otomatis Python.

Untuk pengumpulan, sertakan source code, README, hasil benchmark, dan grafik yang diperlukan.

## Urutan Singkat
Jika `.venv` sudah ada dan Matplotlib sudah terpasang:
```bash
.venv\Scripts\activate
python main.py
python grafik.py
```

Jika Matplotlib belum terpasang:
```bash
.venv\Scripts\activate
python -m pip install matplotlib
python main.py
python grafik.py
```
