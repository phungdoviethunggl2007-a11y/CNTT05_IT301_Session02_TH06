"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi."""

import sys
import timeit

OPENING = 2000000

SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Tính số dư cuối sổ."""
    current = OPENING
    for tx in book:
        if tx[1] == "THU":
            current += tx[2]
        elif tx[1] == "CHI":
            current -= tx[2]
    return current


def running_balances(book):
    """Trả về số dư sau từng giao dịch trong một lượt duyệt."""
    current = OPENING
    result = []
    for tx in book:
        if tx[1] == "THU":
            current += tx[2]
        elif tx[1] == "CHI":
            current -= tx[2]
        result.append(current)
    return result


def next_code(book):
    """Tạo mã giao dịch tiếp theo."""
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    """Thêm giao dịch mới nếu dữ liệu hợp lệ."""
    kind = str(kind_text).strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")
    try:
        amount_string = str(amount_text).strip()
        if not amount_string.isdigit():
            raise ValueError
        amount = int(amount_string)
        if amount <= 0:
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")
    current = balance(book)
    if kind == "CHI" and amount > current:
        raise ValueError(
            f"Không đủ tiền trong quỹ: số dư {money(current)}"
        )
    tx = [next_code(book), kind, amount]
    book.append(tx)
    return tx


def totals(book):
    """Trả về tổng THU, tổng CHI và số dư cuối."""
    income = 0
    expense = 0
    for tx in book:
        if tx[1] == "THU":
            income += tx[2]
        elif tx[1] == "CHI":
            expense += tx[2]
    return income, expense, OPENING + income - expense


def top_expenses(book, k):
    """Lấy k khoản chi lớn nhất, giữ thứ tự sổ nếu số tiền bằng nhau."""
    expenses = []
    for tx in book:
        if tx[1] == "CHI":
            expenses.append(tx)
    expenses.sort(key=lambda tx: tx[2], reverse=True)
    return expenses[:max(0, k)]


def benchmark(sizes, number=10):
    """Đo thời gian tính số dư và dung lượng list sổ quỹ."""
    results = []
    for n in sizes:
        book = make_big_book(n)
        elapsed = timeit.timeit(
            lambda: balance(book),
            number=number
        )
        milliseconds = elapsed / number * 1000
        size_bytes = sys.getsizeof(book)
        results.append((n, milliseconds, size_bytes))

    return results