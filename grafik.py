# Nama     : Syaila Zahwa
# NIM      : 247006111180
# Kelas    : G
# Mata Kuliah : Komputasi Paralel dan Terdistribusi
# Topik/Ide : Parallel Web Simulation

import csv
import os
# pyrefly: ignore [missing-import]
import matplotlib.pyplot as plt
from main import NAMA, NPM, DEFAULT_THREADS, DEFAULT_PROCESSES, DEFAULT_DATA
CSV_FILE = 'benchmark_results.csv'
OUTPUT_FILE = 'benchmark_charts.png'

def load_results(filename=CSV_FILE):
    if not os.path.exists(filename):
        raise FileNotFoundError(f"File '{filename}' tidak ditemukan. Jalankan main.py terlebih dahulu.")
    with open(filename, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for key in ['threads', 'processes', 'data', 'time', 'speedup', 'efficiency', 'mean_ms', 'min_ms', 'max_ms', 'std_dev_ms', 'outliers']:
            row[key] = float(row[key])
        row['threads'] = int(row['threads'])
        row['processes'] = int(row['processes'])
        row['data'] = int(row['data'])
    return rows

def find_row(rows, threads, processes, data):
    for row in rows:
        if row['threads'] == threads and row['processes'] == processes and (row['data'] == data):
            return row
    return None

def plot_benchmark_charts(rows, filename=OUTPUT_FILE):
    default = find_row(rows, DEFAULT_THREADS, DEFAULT_PROCESSES, DEFAULT_DATA)
    if default is None:
        raise ValueError('Konfigurasi default 2T/3P/1800 tidak ditemukan.')
    data_rows = [r for r in rows if r['threads'] == DEFAULT_THREADS and r['processes'] == DEFAULT_PROCESSES]
    data_rows.sort(key=lambda r: r['data'])
    thread_rows = [r for r in rows if r['processes'] == DEFAULT_PROCESSES and r['data'] == DEFAULT_DATA]
    thread_rows.sort(key=lambda r: r['threads'])
    process_rows = [r for r in rows if r['threads'] == DEFAULT_THREADS and r['data'] == DEFAULT_DATA]
    process_rows.sort(key=lambda r: r['processes'])
    speed_rows = rows
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    fig.suptitle(f'Evaluasi Kinerja Parallel Web Simulation\n{NAMA} ({NPM}) | Default: {DEFAULT_THREADS} Thread, {DEFAULT_PROCESSES} Process, {DEFAULT_DATA} Data', fontsize=14, fontweight='bold')
    ax = axes[0, 0]
    x = [r['data'] for r in data_rows]
    y = [r['time'] for r in data_rows]
    ax.plot(x, y, marker='o')
    ax.set_title('1. Waktu vs Jumlah Data\n(2 Thread, 3 Process)')
    ax.set_xlabel('Jumlah Data')
    ax.set_ylabel('Waktu Eksekusi (detik)')
    ax.grid(True, linestyle='--', alpha=0.5)
    for xi, yi in zip(x, y):
        ax.annotate(f'{yi:.2f}s', (xi, yi), textcoords='offset points', xytext=(0, 8), ha='center')
    ax = axes[0, 1]
    x = [r['threads'] for r in thread_rows]
    y = [r['time'] for r in thread_rows]
    ax.plot(x, y, marker='o')
    ax.set_title('2. Waktu vs Jumlah Thread\n(3 Process, 1800 Data)')
    ax.set_xlabel('Jumlah Thread')
    ax.set_ylabel('Waktu Eksekusi (detik)')
    ax.grid(True, linestyle='--', alpha=0.5)
    for xi, yi in zip(x, y):
        ax.annotate(f'{yi:.2f}s', (xi, yi), textcoords='offset points', xytext=(0, 8), ha='center')
    ax = axes[1, 0]
    x = [r['processes'] for r in process_rows]
    y = [r['time'] for r in process_rows]
    ax.plot(x, y, marker='o')
    ax.set_title('3. Waktu vs Jumlah Process\n(2 Thread, 1800 Data)')
    ax.set_xlabel('Jumlah Process')
    ax.set_ylabel('Waktu Eksekusi (detik)')
    ax.grid(True, linestyle='--', alpha=0.5)
    for xi, yi in zip(x, y):
        ax.annotate(f'{yi:.2f}s', (xi, yi), textcoords='offset points', xytext=(0, 8), ha='center')
    ax = axes[1, 1]
    labels = [f"{r['config']}\n({r['threads']}T,{r['processes']}P,{r['data']})" for r in speed_rows]
    y = [r['speedup'] for r in speed_rows]
    positions = list(range(len(speed_rows)))
    ax.bar(positions, y)
    ax.axhline(1.0, linestyle='--', linewidth=1.2)
    ax.set_title('4. Speedup vs Konfigurasi')
    ax.set_ylabel('Speedup (x)')
    ax.set_xlabel('Konfigurasi')
    ax.set_xticks(positions)
    ax.set_xticklabels(labels, rotation=25, ha='right', fontsize=8)
    ax.grid(axis='y', linestyle='--', alpha=0.5)
    for xi, yi in zip(positions, y):
        ax.text(xi, yi + max(y) * 0.02, f'{yi:.2f}x', ha='center', va='bottom', fontsize=8)
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f'[OK] Grafik disimpan sebagai: {filename}')
    plt.show()
if __name__ == '__main__':
    results = load_results()
    plot_benchmark_charts(results)
