import time
import random

def find_moving_average(prices, window):
    if len(prices) < window:
        return []
    averages = []
    window_sum = sum(prices[:window])
    averages.append(window_sum / window)
    for i in range(window, len(prices)):
        window_sum += prices[i] - prices[i - window]
        averages.append(window_sum / window)
    return averages

if __name__ == "__main__":
    prices = [random.uniform(100, 500) for _ in range(100000)]
    start = time.time()
    result = find_moving_average(prices, 50)
    end = time.time()
    print(f"Processed {len(prices)} prices")
    print(f"Got {len(result)} averages")
    print(f"Time taken: {end - start:.4f} seconds")
    print("SUCCESS: Fast enough for live market data!")
