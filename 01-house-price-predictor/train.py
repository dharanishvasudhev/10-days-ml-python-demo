"""Simple linear regression (pure Python) for house price prediction."""

DATA = [(800, 150), (1000, 185), (1200, 220), (1500, 275), (1800, 330), (2000, 365)]

def fit_linear(points):
    n = len(points)
    mx = sum(x for x, _ in points) / n
    my = sum(y for _, y in points) / n
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    intercept = my - slope * mx
    return slope, intercept

if __name__ == '__main__':
    m, b = fit_linear(DATA)
    sqft = 1600
    print(f'Model: price = {m:.4f} * sqft + {b:.2f}')
    print(f'Predicted price for {sqft} sqft: ${m * sqft + b:.2f}k')
