"""
Bộ kiểm tra tự động cho Vinamilk Pallet Planner CLI.
Chạy bằng lệnh: python kiem_tra.py
"""

import subprocess
import sys
from pathlib import Path

from xep_pallet import (
    ways_naive, ways_cached, ways_loop, ways,
    count_calls, layouts, benchmark
)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def test_1_truong_hop_co_so():
    check(ways_naive(1) == 1 and ways_naive(2) == 2,
          "ways_naive sai trường hợp cơ sở")
    ways_cached.cache_clear()
    check(ways_cached(1) == 1 and ways_cached(2) == 2,
          "ways_cached sai trường hợp cơ sở")
    check(ways_loop(1) == 1 and ways_loop(2) == 2,
          "ways_loop sai trường hợp cơ sở")


def test_2_chon_thuat_toan_va_day_dai():
    check(ways(10) == 89, "ways(10) phải bằng 89")
    check(ways(90) == 4660046610375530309, "ways(90) không đúng")
    check(len(str(ways(1000))) == 209,
          "ways(1000) phải có 209 chữ số")


def test_3_dem_so_loi_goi():
    expected = {1: 1, 2: 1, 10: 109, 20: 13529,
                25: 150049, 30: 1664079}
    for n, value in expected.items():
        check(count_calls(n) == value, f"count_calls({n}) không đúng")


def test_4_liet_ke_layout():
    result = layouts(8)
    check(len(result) == 34, "layouts(8) phải có 34 cách")
    check(len(set(result)) == 34, "layouts(8) có cách bị trùng")
    check(result[0] == "1 + 1 + 1 + 1 + 1 + 1 + 1 + 1",
          "Cách bắt đầu bằng pallet 1 m phải được liệt kê trước")
    for layout in result:
        total = sum(int(piece.strip()) for piece in layout.split("+"))
        check(total == 8, f"Cách xếp không đủ 8 m: {layout}")


def test_5_benchmark():
    result = benchmark()
    check([row[0] for row in result] == [20, 24, 28],
          "benchmark phải đo n = 20, 24, 28")
    check(all(row[1] >= 0 and row[2] >= 0 for row in result),
          "Thời gian đo không hợp lệ")
    for n in (20, 24, 28):
        check(ways_naive(n) == ways_cached(n),
              f"Hai thuật toán cho kết quả khác nhau tại n={n}")


def test_6_kiem_tra_gioi_han():
    cases = [(ways, [0, -1, 1001, 1.5, "10", True]),
             (layouts, [0, -1, 9, 1.5, "3", True])]
    for function, values in cases:
        for value in values:
            try:
                function(value)
            except ValueError:
                continue
            raise AssertionError(
                f"{function.__name__}({value!r}) phải báo ValueError"
            )



def test_7_chay_cli():
    main_file = Path(__file__).with_name("main.py")

    inputs = "\n".join([
        "x",
        "1", "abc",
        "1", "10",
        "2", "31",
        "3", "8",
        "5",
        ""
    ])

    # Ép chương trình con sử dụng UTF-8
    env = dict(__import__("os").environ)
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"

    process = subprocess.run(
        [sys.executable, str(main_file)],
        input=inputs,
        text=True,
        encoding="utf-8",
        capture_output=True,
        timeout=15,
        cwd=str(main_file.parent),
        env=env
    )

    output = process.stdout

    check(process.returncode == 0,
          f"main.py lỗi: {process.stderr}")

    required_messages = [
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Lỗi: Chiều dài phải là số nguyên từ 1 đến 1000 mét",
        "Dãy 10 m có 89 cách xếp (tính bằng lru_cache).",
        "Lỗi: Chiều dài phải là số nguyên từ 1 đến 30 mét",
        "Có 34 cách xếp dãy 8 m:",
        "Đã thoát chương trình."
    ]

    for message in required_messages:
        check(message in output, f"CLI thiếu thông báo: {message}")


def main():
    tests = [
        test_1_truong_hop_co_so,
        test_2_chon_thuat_toan_va_day_dai,
        test_3_dem_so_loi_goi,
        test_4_liet_ke_layout,
        test_5_benchmark,
        test_6_kiem_tra_gioi_han,
        test_7_chay_cli
    ]

    print("===== KIỂM TRA VINAMILK PALLET PLANNER CLI =====")
    passed = 0
    for number, test in enumerate(tests, start=1):
        try:
            test()
            passed += 1
            print(f"Mục {number}/7: ĐẠT")
        except Exception as error:
            print(f"Mục {number}/7: KHÔNG ĐẠT - {error}")

    print(f"Kết quả: {passed}/7 mục đạt.")
    if passed == 7:
        print("HOÀN THÀNH: Tất cả 7 mục kiểm tra đều đạt.")
    else:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
