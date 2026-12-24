"""Z-score temperature anomaly detector."""
import statistics

TEMPS_C = [28.1, 28.4, 27.9, 28.5, 29.0, 35.8, 28.3, 27.8, 28.2, 22.0]

def find_anomalies(values, threshold=1.8):
    mean = statistics.mean(values)
    stdev = statistics.stdev(values)
    return [(day + 1, val, (val - mean) / stdev) for day, val in enumerate(values) if abs((val - mean) / stdev) >= threshold]

if __name__ == '__main__':
    for day, val, z in find_anomalies(TEMPS_C):
        print(f'Day {day}: {val:.1f} C (z-score={z:+.2f})')
