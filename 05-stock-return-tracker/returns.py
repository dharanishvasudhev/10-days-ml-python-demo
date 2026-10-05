prices = [100, 104, 102, 108, 112]
rets = [round((b - a) / a * 100, 2) for a, b in zip(prices, prices[1:])]
print('Daily %:', rets)
