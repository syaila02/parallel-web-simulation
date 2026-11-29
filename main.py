# Nama     : Syaila Zahwa
# NIM      : 247006111180
# Kelas    : G
# Mata Kuliah : Komputasi Paralel dan Terdistribusi
# Topik/Ide : Parallel Web Simulation

import csv
import math
import random
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
NAMA = 'Syaila Zahwa'
NPM = '247006111180'
KELAS = 'G'
MATKUL = 'Komputasi Paralel dan Terdistribusi'
TOPIK = 'Parallel Web Simulation'
LAST_TWO = int(NPM[-2:])
MIDDLE_TWO = int(NPM[len(NPM) // 2 - 1:len(NPM) // 2 + 1])
LAST_THREE = int(NPM[-3:])
DEFAULT_THREADS = LAST_TWO % 4 + 2
DEFAULT_PROCESSES = MIDDLE_TWO % 3 + 2
DEFAULT_DATA = LAST_THREE * 10
SEED = int(NPM)
CPU_ITERATIONS = 149
RESULTS_CSV = 'benchmark_results.csv'

def validate_parameters():
    assert DEFAULT_THREADS == 2
    assert DEFAULT_PROCESSES == 3
    assert DEFAULT_DATA == 1800
    print('Parameter berdasarkan NIM')
    print(f'  NIM             : {NPM}')
    print(f'  Dua digit akhir : {LAST_TWO}')
    print(f'  Dua digit tengah: {MIDDLE_TWO}')
    print(f'  Tiga digit akhir: {LAST_THREE}')
    print(f'  Thread default  : {DEFAULT_THREADS}')
    print(f'  Process default : {DEFAULT_PROCESSES}')
    print(f'  Data default    : {DEFAULT_DATA}')
    print(f'  random.seed     : {SEED}')
    print()

def simulate_http_request(request_id):
    rng = random.Random(SEED + request_id)
    delay = rng.uniform(0.001, 0.0035)
    time.sleep(delay)
    response_ms = rng.gauss(180.0, 35.0)
    if rng.random() < 0.05:
        response_ms += rng.uniform(150.0, 350.0)
    return max(10.0, round(response_ms, 2))

def fetch_requests_sequential(n_data):
    return [simulate_http_request(i) for i in range(n_data)]

def fetch_requests_parallel(n_data, num_threads):
    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        return list(executor.map(simulate_http_request, range(n_data)))

def calculate_quartile_bounds(data):
    if not data:
        return (float('-inf'), float('inf'))
    sorted_data = sorted(data)
    n = len(sorted_data)
    q1 = sorted_data[int(0.25 * n)]
    q3 = sorted_data[int(0.75 * n)]
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    return (lower_bound, upper_bound)

def analyze_chunk_worker(args):
    chunk, lower_bound, upper_bound = args
    if not chunk:
        return {'count': 0, 'sum': 0.0, 'sum_sq': 0.0, 'min': float('inf'), 'max': float('-inf'), 'outliers': 0}
    n = len(chunk)
    c_sum = sum(chunk)
    c_sum_sq = sum((x * x for x in chunk))
    c_min = min(chunk)
    c_max = max(chunk)
    outlier_count = 0
    dummy = 0.0
    for val in chunk:
        for k in range(1, CPU_ITERATIONS + 1):
            dummy += math.sin(val + k) * math.cos(val - k)
        if val < lower_bound or val > upper_bound:
            outlier_count += 1
    _ = dummy
    return {'count': n, 'sum': c_sum, 'sum_sq': c_sum_sq, 'min': c_min, 'max': c_max, 'outliers': outlier_count}

def chunkify(data, num_chunks):
    if num_chunks <= 0:
        raise ValueError('num_chunks harus lebih besar dari 0')
    n = len(data)
    if n == 0:
        return []
    num_chunks = min(num_chunks, n)
    base_size, remainder = divmod(n, num_chunks)
    chunks = []
    start = 0
    for i in range(num_chunks):
        size = base_size + (1 if i < remainder else 0)
        chunks.append(data[start:start + size])
        start += size
    return chunks

def reduce_statistics(chunk_results):
    total_count = sum((r['count'] for r in chunk_results))
    if total_count == 0:
        return {'mean': 0.0, 'min': 0.0, 'max': 0.0, 'std_dev': 0.0, 'outliers': 0}
    total_sum = sum((r['sum'] for r in chunk_results))
    total_sum_sq = sum((r['sum_sq'] for r in chunk_results))
    global_min = min((r['min'] for r in chunk_results))
    global_max = max((r['max'] for r in chunk_results))
    total_outliers = sum((r['outliers'] for r in chunk_results))
    mean = total_sum / total_count
    variance = max(0.0, total_sum_sq / total_count - mean ** 2)
    std_dev = math.sqrt(variance)
    return {'mean': mean, 'min': global_min, 'max': global_max, 'std_dev': std_dev, 'outliers': total_outliers}

def analyze_data_sequential(data):
    lower, upper = calculate_quartile_bounds(data)
    result = analyze_chunk_worker((data, lower, upper))
    return reduce_statistics([result])

def analyze_data_parallel(data, num_processes):
    if num_processes <= 0:
        raise ValueError('num_processes harus lebih besar dari 0')
    lower, upper = calculate_quartile_bounds(data)
    chunks = chunkify(data, num_processes)
    worker_args = [(chunk, lower, upper) for chunk in chunks]
    with ProcessPoolExecutor(max_workers=num_processes) as executor:
        chunk_results = list(executor.map(analyze_chunk_worker, worker_args))
    return reduce_statistics(chunk_results)

def run_hybrid_pipeline(num_threads, num_processes, n_data):
    if num_threads <= 0 or num_processes <= 0 or n_data <= 0:
        raise ValueError('threads, processes, dan data harus > 0')
    random.seed(SEED)
    t_start = time.perf_counter()
    if num_threads == 1:
        data = fetch_requests_sequential(n_data)
    else:
        data = fetch_requests_parallel(n_data, num_threads)
    if num_processes == 1:
        stats = analyze_data_sequential(data)
    else:
        stats = analyze_data_parallel(data, num_processes)
    t_total = time.perf_counter() - t_start
    return (t_total, stats)

def calculate_speedup(baseline_t1, tn):
    return baseline_t1 / tn if tn > 0 else 0.0

def calculate_efficiency(speedup, processes):
    return speedup / processes * 100.0 if processes > 0 else 0.0

def run_experiment(config_name, threads, processes, n_data, baseline_t1):
    tn, stats = run_hybrid_pipeline(threads, processes, n_data)
    speedup = calculate_speedup(baseline_t1, tn)
    efficiency = calculate_efficiency(speedup, processes)
    return {'config': config_name, 'threads': threads, 'processes': processes, 'data': n_data, 'time': tn, 'speedup': speedup, 'efficiency': efficiency, 'mean_ms': stats['mean'], 'min_ms': stats['min'], 'max_ms': stats['max'], 'std_dev_ms': stats['std_dev'], 'outliers': stats['outliers']}

def save_results_csv(results, filename=RESULTS_CSV):
    fields = ['config', 'threads', 'processes', 'data', 'time', 'speedup', 'efficiency', 'mean_ms', 'min_ms', 'max_ms', 'std_dev_ms', 'outliers']
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

def print_results(results, baseline_t1):
    print('\n' + '=' * 100)
    print('TABEL HASIL EKSPERIMEN')
    print('=' * 100)
    print(f"{'No':<3} {'Konfigurasi':<28} {'Thread':>7} {'Process':>8} {'Data':>7} {'Waktu(s)':>10} {'Speedup':>10} {'Efisiensi':>12}")
    print('-' * 100)
    for i, r in enumerate(results, 1):
        print(f"{i:<3} {r['config']:<28} {r['threads']:>7} {r['processes']:>8} {r['data']:>7} {r['time']:>10.2f} {r['speedup']:>9.2f}x {r['efficiency']:>10.1f}%")
    print('-' * 100)
    print(f'Baseline sekuensial (1 Thread, 1 Process): {baseline_t1:.2f} s')
    print('=' * 100)
    print('\nRingkasan statistik dari konfigurasi:')
    for r in results:
        print(f"- {r['config']}: mean={r['mean_ms']:.2f} ms, min={r['min_ms']:.2f} ms, max={r['max_ms']:.2f} ms, std={r['std_dev_ms']:.2f} ms, outlier={r['outliers']}")

def build_experiment_configs():
    return [{'config': 'Data 600', 'threads': DEFAULT_THREADS, 'processes': DEFAULT_PROCESSES, 'data': 600}, {'config': 'Data 1200', 'threads': DEFAULT_THREADS, 'processes': DEFAULT_PROCESSES, 'data': 1200}, {'config': 'Data 1800 (Default)', 'threads': DEFAULT_THREADS, 'processes': DEFAULT_PROCESSES, 'data': 1800}, {'config': 'Thread 4', 'threads': 4, 'processes': DEFAULT_PROCESSES, 'data': DEFAULT_DATA}, {'config': 'Thread 6', 'threads': 6, 'processes': DEFAULT_PROCESSES, 'data': DEFAULT_DATA}, {'config': 'Process 6', 'threads': DEFAULT_THREADS, 'processes': 6, 'data': DEFAULT_DATA}]

def main():
    baseline_t1, _ = run_hybrid_pipeline(1, 1, DEFAULT_DATA)
    results = []
    for config in build_experiment_configs():
        results.append(run_experiment(config['config'], config['threads'], config['processes'], config['data'], baseline_t1))
    save_results_csv(results)
    default_result = next((result for result in results if result['threads'] == DEFAULT_THREADS and result['processes'] == DEFAULT_PROCESSES and (result['data'] == DEFAULT_DATA)))
    print()
    print(f'Hybrid Project by: {NAMA}')
    print(f'NIM: {NPM}')
    print(f'Class: {KELAS}')
    print(f'Course: {MATKUL}')
    print(f'Topic/Idea: {TOPIK}')
    print()
    print(f"Threads: {default_result['threads']} | Processes: {default_result['processes']} | Data: {default_result['data']}")
    print(f"Total Time: {default_result['time']:.2f} s")
    print(f"Speedup: {default_result['speedup']:.2f}x")
    print(f"Efficiency: {default_result['efficiency']:.1f}%")
    print()
    print_results(results, baseline_t1)
if __name__ == '__main__':
    main()
