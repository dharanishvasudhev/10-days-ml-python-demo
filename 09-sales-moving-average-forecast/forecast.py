"""3-day moving average sales smoothing & next-day forecast."""

SALES = [120, 135, 128, 150, 162, 158, 175, 180, 192, 205]

def moving_average(series, window=3):
    return [sum(series[i:i + window]) / window for i in range(len(series) - window + 1)]

if __name__ == '__main__':
    ma = moving_average(SALES, window=3)
    print('3-day MAs:', [round(v, 1) for v in ma])
    print(f'Next-day forecast: {ma[-1]:.1f} units')
