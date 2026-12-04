
from functools import lru_cache
from time import perf_counter


# 1. Tính số cách xếp bằng đệ quy thông thường
def ways_naive(n):
    """
    Tính số cách xếp dãy n mét bằng đệ quy.
    Không sử dụng bộ nhớ đệm.
    """
    if n == 1:
        return 1

    if n == 2:
        return 2

    return ways_naive(n - 1) + ways_naive(n - 2)


# 2. Tính số cách xếp bằng đệ quy có ghi nhớ
@lru_cache(maxsize=None)
def ways_cached(n):
    """
    Tính số cách xếp bằng đệ quy có lru_cache.
    Mỗi giá trị n chỉ cần tính một lần.
    """
    if n == 1:
        return 1

    if n == 2:
        return 2

    return ways_cached(n - 1) + ways_cached(n - 2)


# 3. Tính số cách xếp bằng vòng lặp
def ways_loop(n):
    """
    Tính số cách xếp bằng vòng lặp.
    Phù hợp với dãy dài vì không sử dụng đệ quy.
    """
    if n == 1:
        return 1

    if n == 2:
        return 2

    previous_two = 1
    previous_one = 2

    for _ in range(3, n + 1):
        current = previous_one + previous_two
        previous_two = previous_one
        previous_one = current

    return previous_one


# 4. Hàm lựa chọn cách tính phù hợp
def ways(n):
    """
    n <= 400: dùng ways_cached.
    n > 400: dùng ways_loop.
    """
    if type(n) is not int or n < 1 or n > 1000:
        raise ValueError(
            "Lỗi: Chiều dài phải là số nguyên từ 1 đến 1000 mét"
        )

    if n <= 400:
        return ways_cached(n)

    return ways_loop(n)


# 5. Đếm số lời gọi của cách đệ quy không ghi nhớ
def count_calls(n):
    """
    Đếm số lần gọi của ways_naive mà không thực sự chạy ways_naive.
    """
    if n == 1 or n == 2:
        return 1

    return 1 + count_calls(n - 1) + count_calls(n - 2)


# 6. Liệt kê tất cả cách xếp pallet
def layouts(n):
    """
    Trả về danh sách các cách xếp.
    Mỗi cách được biểu diễn bằng chuỗi, ví dụ: '1 + 2 + 1'.
    Nhánh pallet 1 mét được xét trước pallet 2 mét.
    """
    if type(n) is not int or n < 1 or n > 8:
        raise ValueError(
            "Lỗi: Chiều dài phải là số nguyên từ 1 đến 8 mét"
        )

    if n == 1:
        return ["1"]

    if n == 2:
        return ["1 + 1", "2"]

    # Các cách bắt đầu bằng pallet 1 mét
    result_one = [
        "1 + " + layout
        for layout in layouts(n - 1)
    ]

    # Các cách bắt đầu bằng pallet 2 mét
    result_two = [
        "2 + " + layout
        for layout in layouts(n - 2)
    ]

    return result_one + result_two


# 7. Đo thời gian thực hiện hai cách tính
def benchmark():
    """
    Đo ways_naive và ways_cached với n = 20, 24, 28.
    Xóa cache trước mỗi lần chạy ways_cached.
    Trả về danh sách (n, thời gian naive, thời gian cached).
    """
    results = []

    def measure_naive(n):
        start = perf_counter()
        ways_naive(n)
        end = perf_counter()
        return (end - start) * 1000

    def measure_cached(n):
        # Xóa cache trước mỗi lần đo
        ways_cached.cache_clear()

        start = perf_counter()
        ways_cached(n)
        end = perf_counter()
        return (end - start) * 1000

    def run_measure(index):
        # Các giá trị cần đo
        test_values = [20, 24, 28]

        if index >= len(test_values):
            return

        n = test_values[index]

        naive_time = measure_naive(n)
        cached_time = measure_cached(n)

        results.append((n, naive_time, cached_time))

        run_measure(index + 1)

    run_measure(0)
    return results
