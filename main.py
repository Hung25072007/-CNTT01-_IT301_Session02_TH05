from quet_the import (
    make_logs, to_text, latest, add_swipe,
    count_card, busiest_hour, benchmark
)

SIZES = (20000, 40000, 80000)

def show_menu():
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")

def latest_menu(logs):
    k_text = input("Số lượt cần xem: ")

    try:
        k = int(k_text)

        if k <= 0:
            raise ValueError

        result = latest(logs, k)

        for i, log in enumerate(result, 1):
            print(f"{i}. {to_text(log[1])} | {log[0]}")

    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")

def add_menu(logs):
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")

    try:
        new_swipe = add_swipe(logs, card, time_text)

        print(
            f"Đã ghi lượt {new_swipe[0]} lúc "
            f"{to_text(new_swipe[1])}. Tổng {len(logs)} lượt."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")

def search_menu(logs):
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ")

    if choice == "1":
        card = input("Mã thẻ: ").strip().upper()
        total = count_card(logs, card)

        print(f"Thẻ {card} quẹt {total} lượt.")

    elif choice == "2":
        hour, total = busiest_hour(logs)

        if hour is None:
            print("Nhật ký chưa có lượt quẹt.")
        else:
            print(
                f"Giờ đông nhất: {to_text(hour * 60)}-"
                f"{to_text(hour * 60 + 59)} với {total} lượt."
            )

    else:
        print("Lựa chọn không hợp lệ.")

def benchmark_menu():
    results = benchmark(SIZES)

    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    previous_count = None
    previous_busiest = None

    for n, count_time, busiest_time in results:
        count_text = f"{count_time:.2f}"
        busiest_text = f"{busiest_time:.2f}"

        if previous_count is not None and previous_count > 0:
            count_ratio = count_time / previous_count
            busiest_ratio = busiest_time / previous_busiest

            count_text += f" (x{count_ratio:.2f})"
            busiest_text += f" (x{busiest_ratio:.2f})"

        print(f"{n} | {count_text} | {busiest_text}")

        previous_count = count_time
        previous_busiest = busiest_time

def main():
    logs = make_logs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            latest_menu(logs)

        elif choice == "2":
            add_menu(logs)

        elif choice == "3":
            search_menu(logs)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
