import random
import time
from functools import lru_cache
from lru_cache import LRUCache

def make_queries(n: int, q: int, hot_pool: int = 30, p_hot: float = 0.95, p_update: float = 0.03) -> list[tuple]:
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1))
           for _ in range(hot_pool)]
    queries = []
    for _ in range(q):
        if random.random() < p_update:        # ~3% запитів — Update
            idx = random.randint(0, n-1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:                                 # ~97% — Range
            if random.random() < p_hot:       # 95% — «гарячі» діапазони
                left, right = random.choice(hot)
            else:                             # 5% — випадкові діапазони
                left = random.randint(0, n-1)
                right = random.randint(left, n-1)
            queries.append(("Range", left, right))
    return queries

# Функція для обчислення суми на відрізку без кешу
def range_sum_no_cache(array: list[int], L: int, R: int) -> int:
    return sum(array[L:R + 1])

# Функція для оновлення елемента без кешу
def update_no_cache(array: list[int], index: int, value: int) -> None:
    array[index] = value


def make_cached_ops(maxsize: int = 1000) -> tuple:
    cache = LRUCache(maxsize)

    def range_sum_with_cache(array: list[int], L: int, R: int) -> int:
        key = (L, R)

        cached_result = cache.get(key)
        
        if cached_result != -1:
            return cached_result
        
        result = sum(array[L:R + 1])
        
        cache.put(key, result)
        
        return result

    def update_with_cache(array: list[int], index: int, value: int) -> None:
        array[index] = value
        
        keys_to_remove = []
        
        for key in cache.cache.keys():
            if isinstance(key, tuple) and len(key) == 2:
                left, right = key
                if left <= index <= right:
                    keys_to_remove.append(key)
        
        for key in keys_to_remove:
            if key in cache.cache:
                node = cache.cache[key]
                cache.list.remove(node)
                del cache.cache[key]

    return range_sum_with_cache, update_with_cache


def main():
    n = 100_000  # Розмір масиву
    q = 50_000  # Кількість запитів

    # Ініціалізація масиву випадковими значеннями
    base = [random.randint(1, 100) for _ in range(n)]

    # Генерація запитів
    queries = make_queries(n, q)

    # Виконання запитів без кешу
    array = base.copy()  # Копіюємо базовий масив для роботи без кешу
    start_no_cache = time.time()
    for query in queries:
        if query[0] == "Update":
            update_no_cache(array, query[1], query[2])
        else:
            range_sum_no_cache(array, query[1], query[2])
    duration_no_cache = time.time() - start_no_cache
    print(f"{'Без кешу:':<10}{duration_no_cache:<5.2f} c")

    # Виконання запитів з кешем
    array = base.copy()  # Копіюємо базовий масив для роботи з кешем
    range_sum_with_cache, update_with_cache = make_cached_ops(maxsize=1000)
    start_with_cache = time.time()
    for query in queries:
        if query[0] == "Update":
            update_with_cache(array, query[1], query[2])
        else:
            range_sum_with_cache(array, query[1], query[2])
    duration_with_cache = time.time() - start_with_cache
    print(f"{'LRU-кеш:':<10}{duration_with_cache:<5.2f} c  (прискорення: ×{duration_no_cache / duration_with_cache:.2f})")


if __name__ == "__main__":
    main()