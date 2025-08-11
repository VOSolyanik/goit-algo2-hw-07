import timeit
import matplotlib.pyplot as plt
from functools import lru_cache
from splay_tree import SplayTree

@lru_cache(maxsize=None)
def fibonacci_lru(n: int) -> int:
    if n < 0:
        raise ValueError("n should be a non-negative integer")
    if n < 2:
        return n
    return fibonacci_lru(n - 1) + fibonacci_lru(n - 2)

def fibonacci_splay(n: int, tree: SplayTree) -> int:
    if n < 0:
        raise ValueError("n should be a non-negative integer")

    cached = tree.find(n)
    if cached is not None:
        return cached
    
    if n < 2:
        tree.insert(n, n)
        return n
    
    result = fibonacci_splay(n - 1, tree) + fibonacci_splay(n - 2, tree)
    tree.insert(n, result)
    return result

def measure_time(func, *args) -> float:
    return timeit.timeit(lambda: func(*args), number=10) / 10

def draw_chart(n_values: list[int], lru_times: list[float], splay_times: list[float]) -> None:
    plt.plot(n_values, lru_times, label='LRU Cache', marker='o')
    plt.plot(n_values, splay_times, label='Splay Tree', marker='x')
    plt.xlabel('n (Fibonacci Index)')
    plt.ylabel('Time (seconds)')
    plt.title('Fibonacci Calculation Time Comparison')
    plt.legend()
    plt.grid(True)
    plt.show()

def main():
    n_values = range(0, 1000, 50)
    lru_times: list[float] = []
    splay_times: list[float] = []
    
    
    print(f"{'n':<10}{'LRU Cache Time (s)':<20}{'Splay Tree Time (s)':<20}")
    print("-" * 50)
    for n in n_values:
        fibonacci_lru.cache_clear()
        lru_time = measure_time(fibonacci_lru, n)
        lru_times.append(lru_time)
        
        splay_tree = SplayTree()
        splay_time = measure_time(fibonacci_splay, n, splay_tree)
        splay_times.append(splay_time)
        
        print(f"{n:<10}{lru_time:<20.8f}{splay_time:<20.8f}")

    draw_chart(n_values, lru_times, splay_times)

if __name__ == "__main__":
    main()
