# Parallel Web Simulation - UTS Komputasi Paralel dan Terdistribusi

## Identitas
- Nama: Syaila Zahwa
- NPM: 247006111180
- Kelas: G
- Mata Kuliah: Komputasi Paralel dan Terdistribusi
- Topik: Parallel Web Simulation

## Deskripsi
Program ini mensimulasikan pemrosesan request web secara paralel (*hybrid*) menggunakan dua paradigma dari modul `concurrent.futures`:
1. `ThreadPoolExecutor` untuk tahap simulasi request HTTP yang bersifat *I/O-bound* (`fetch_requests_parallel`).
2. `ProcessPoolExecutor` untuk tahap analisis statistik dan perhitungan beban CPU yang bersifat *CPU-bound* dengan pola *map-reduce* (`analyze_data_parallel`).

Program juga melakukan benchmark terhadap baseline sekuensial serta enam konfigurasi eksperimen, lalu menyimpan hasilnya ke `benchmark_results.csv`.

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

Program menggunakan `random.seed(NPM)` (dan seed per-request berbasis `NPM`) untuk menjaga konsistensi data acak hasil simulasi (seperti nilai response time, rata-rata, standar deviasi, dan jumlah outlier). Namun, **waktu eksekusi benchmark (serta nilai speedup dan efisiensi) dapat berbeda pada setiap percobaan** karena dipengaruhi oleh kondisi perangkat, beban sistem/aplikasi lain yang sedang berjalan, serta penjadwalan *thread* maupun *process* oleh sistem operasi.

## Isi Folder
```text
parallel_web_simulation/
├── .gitignore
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
- `os`
- `concurrent.futures`

Library eksternal:
- `matplotlib` (digunakan oleh `grafik.py`)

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

`main.py` akan menjalankan baseline sekuensial (`1 Thread, 1 Process, 1800 Data`) diikuti enam konfigurasi eksperimen, lalu menampilkan identitas, ringkasan konfigurasi default, tabel perbandingan kinerja, serta ringkasan statistik di terminal. Seluruh hasil eksperimen disimpan (dan diperbarui setiap kali dijalankan) ke `benchmark_results.csv`.

### 2. Buat grafik
Setelah `main.py` selesai:
```bash
python grafik.py
```

`grafik.py` membaca data dari `benchmark_results.csv` tanpa menjalankan benchmark ulang, lalu menghasilkan (atau memperbarui) gambar grafik `benchmark_charts.png` dan menampilkannya di jendela grafik. Tutup jendela grafik tersebut untuk kembali ke prompt terminal.

Output grafik:
```text
benchmark_charts.png
```

## Konfigurasi Eksperimen

Sebelum menjalankan tabel eksperimen di bawah ini, program terlebih dahulu menjalankan baseline sekuensial (`1 Thread, 1 Process, 1800 Data`) sebagai acuan perhitungan `speedup`.

| Konfigurasi | Threads | Processes | Data |
|---|---:|---:|---:|
| Data 600 | 2 | 3 | 600 |
| Data 1200 | 2 | 3 | 1200 |
| Data 1800 (Default) | 2 | 3 | 1800 |
| Thread 4 | 4 | 3 | 1800 |
| Thread 6 | 6 | 3 | 1800 |
| Process 6 | 2 | 6 | 1800 |

## Output
Alur output project:
- `main.py` → memperbarui `benchmark_results.csv`
- `grafik.py` → membaca `benchmark_results.csv` dan menghasilkan `benchmark_charts.png`

Metrik yang dihasilkan per konfigurasi:
- waktu eksekusi (`time`, dalam detik)
- `speedup` terhadap baseline sekuensial
- `efficiency` (`speedup / processes * 100%`)
- rata-rata response time (`mean_ms`)
- minimum response time (`min_ms`)
- maksimum response time (`max_ms`)
- standar deviasi response time (`std_dev_ms`)
- jumlah outlier (`outliers`, metode IQR)

## Catatan `.venv` dan `__pycache__`
Folder berikut **tidak perlu dimasukkan ke ZIP pengumpulan**:
```text
.venv/
__pycache__/
```

`.venv` hanya digunakan sebagai environment Python lokal untuk menjalankan program. `__pycache__` merupakan cache otomatis Python.

Untuk pengumpulan, sertakan source code (`main.py`, `grafik.py`), `README.md`, hasil benchmark (`benchmark_results.csv`), dan grafik (`benchmark_charts.png`).

## Urutan Singkat
Di terminal PowerShell VS Code, jika `.venv` sudah ada dan Matplotlib sudah terpasang:
```powershell
.venv\Scripts\Activate.ps1
python main.py
python grafik.py
```

Jika Matplotlib belum terpasang di `.venv`:
```powershell
.venv\Scripts\Activate.ps1
python -m pip install matplotlib
python main.py
python grafik.py
```

*(Jika menggunakan Command Prompt/CMD, ganti `.venv\Scripts\Activate.ps1` dengan `.venv\Scripts\activate`.)*
