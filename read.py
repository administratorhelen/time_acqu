import numpy as np
from libreVNA import libreVNA
import time

def main(num_points=3000):
    vna = libreVNA('localhost', 19542)

    # 计时起点：准备读取数据
    start_time = time.perf_counter()
    data = vna.query(":VNA:TRACE:DATA? S11")
    # 计时终点：数据已经从VNA返回  
    end_time = time.perf_counter()
    sweep_total_ms = (end_time - start_time) * 1000
    print(f"本次获取S11数据总耗时（扫描+传回）：{sweep_total_ms:.2f} ms")

    try:
        S11 = vna.parse_VNA_trace_data(data)
        frequencies = [point[0] for point in S11]
        s11_complex = [point[1] for point in S11]
    except Exception as e:
        values = data.split(',')
        if len(values) % 3 == 0:
            frequencies = []
            s11_complex = []
            for i in range(0, len(values), 3):
                freq = float(values[i])
                real = float(values[i + 1])
                imag = float(values[i + 2])
                frequencies.append(freq)
                s11_complex.append(complex(real, imag))
        else:
            raise Exception(f"a: {len(values)}, b")
    s11_magnitude_db = [20 * np.log10(np.abs(s11)) for s11 in s11_complex]
    frequencies_ghz = [freq / 1e9 for freq in frequencies]
    actual_points = min(num_points, len(frequencies_ghz))
    result = []
    for i in range(actual_points):
        freq_val = round(frequencies_ghz[i], 2)
        mag_val = round(abs(s11_magnitude_db[i]), 2)
        result.append([freq_val, mag_val])
    return np.array(result, dtype=float)

if __name__ == "__main__":
    # 整个程序总计时
    program_start = time.perf_counter()
    res = main()
    program_end = time.perf_counter()
    total_ms = (program_end - program_start) * 1000
    print(f"===== 整个程序运行总耗时：{total_ms:.2f} ms =====")