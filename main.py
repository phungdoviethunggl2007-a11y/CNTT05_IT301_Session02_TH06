"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""

from so_quy import (
    make_book, money, balance, running_balances,
    add_tx, totals, top_expenses, benchmark
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Định dạng một dòng giao dịch."""
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    """Menu xem sổ quỹ."""
    print("\n===== XEM SỔ QUỸ =====")
    print("1. Xem toàn bộ giao dịch")
    print("2. Xem k giao dịch gần nhất")
    choice = input("Chọn: ").strip()
    if choice == "1":
        balances = running_balances(book)
        for tx, current in zip(book, balances):
            print(f"{format_tx(tx)} | số dư {money(current)}")

    elif choice == "2":
        try:
            k = int(input("Nhập số giao dịch cần xem: ").strip())
            if k <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        for tx in reversed(book[-k:]):
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Menu ghi giao dịch."""
    kind = input("Nhập loại giao dịch (THU/CHI): ")
    amount = input("Nhập số tiền: ")
    try:
        tx = add_tx(book, kind, amount)
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def report_menu(book):
    """Menu báo cáo."""
    print("\n===== BÁO CÁO =====")
    print("1. Tổng thu, tổng chi và số dư")
    print("2. Top 3 khoản chi lớn nhất")

    choice = input("Chọn: ").strip()
    if choice == "1":
        income, expense, current = totals(book)
        print(
            f"Tổng thu: {money(income)} | "
            f"Tổng chi: {money(expense)} | "
            f"Số dư: {money(current)}"
        )

    elif choice == "2":
        expenses = top_expenses(book, 3)
        if not expenses:
            print("Chưa có khoản chi nào.")
            return
        for index, tx in enumerate(expenses, start=1):
            print(f"{index}. {format_tx(tx)}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Menu đo hiệu năng."""
    results = benchmark(SIZES)
    print("\nn | tính số dư (ms) | getsizeof list sổ (byte)")
    previous_time = None
    for n, elapsed, size in results:
        if previous_time is None:
            print(f"{n} | {elapsed:.2f} | {size}")
        else:
            ratio = elapsed / previous_time if previous_time else 0
            print(f"{n} | {elapsed:.2f} (x{ratio:.1f}) | {size}")
        previous_time = elapsed


def main():
    """Vòng lặp menu chính."""
    book = make_book()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()
        if choice == "1":
            view_menu(book)
        elif choice == "2":
            add_menu(book)
        elif choice == "3":
            report_menu(book)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print(
                f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!"
            )
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()