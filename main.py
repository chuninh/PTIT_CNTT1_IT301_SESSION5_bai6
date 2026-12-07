import sys

sys.stdout.reconfigure(encoding="utf-8")
from xep_pallet import (
    ways,
    ways_naive,
    ways_cached,
    ways_loop,
    count_calls,
    layouts,
    benchmark
)


# Định dạng kết quả: nếu quá 30 chữ số thì chỉ in số chữ số
def format_result(number):
    number_text = str(number)

    if len(number_text) > 30:
        return f"số có {len(number_text)} chữ số"

    return number_text


# Nhập số nguyên và kiểm tra giới hạn
def read_length(limit):
    raw_value = input("Chiều dài dãy kệ (m): ").strip()

    try:
        # Chỉ chấp nhận số nguyên, không nhận số thực hoặc chuỗi khác
        if not raw_value or raw_value.lstrip("+").isdigit() is False:
            raise ValueError

        n = int(raw_value)

        if n < 1 or n > limit:
            raise ValueError

        return n

    except ValueError:
        print(
            f"Lỗi: Chiều dài phải là số nguyên từ 1 đến {limit} mét"
        )
        return None


# Chức năng 1: Tính số cách xếp
def show_ways():
    n = read_length(1000)

    if n is None:
        return

    result = ways(n)

    if n <= 400:
        method = "lru_cache"
    else:
        method = "vòng lặp"

    print(
        f"Dãy {n} m có {format_result(result)} cách xếp "
        f"(tính bằng {method})."
    )


# Chức năng 2: Đếm số lời gọi
def show_calls():
    n = read_length(30)

    if n is None:
        return

    result = count_calls(n)

    print(f"Đệ quy không nhớ với n = {n} có {result} lời gọi.")


# Chức năng 3: Liệt kê các cách xếp
def show_layouts():
    n = read_length(8)

    if n is None:
        return

    result = layouts(n)

    print(f"Có {len(result)} cách xếp dãy {n} m:")

    def display(items, index=0):
        if index >= len(items):
            return

        print(f"{index + 1}. {items[index]}")
        display(items, index + 1)

    display(result)


# Chức năng 4: Đo thời gian
def show_benchmark():
    results = benchmark()

    print("n | không nhớ (ms) | lru_cache (ms)")

    def display(items, index=0):
        if index >= len(items):
            return

        n, naive_time, cached_time = items[index]

        print(
            f"{n} | {naive_time:.3f} | {cached_time:.3f}"
        )

        display(items, index + 1)

    display(results)


# Chương trình chính
def main():
    while True:
        print("\n===== VINAMILK BÌNH DƯƠNG - XẾP PALLET =====")
        print("1. Số cách xếp một dãy kệ")
        print("2. Số lời gọi của bản không nhớ")
        print("3. Liệt kê các cách xếp")
        print("4. Đo bản không nhớ và bản lru_cache")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_ways()

        elif choice == "2":
            show_calls()

        elif choice == "3":
            show_layouts()

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
