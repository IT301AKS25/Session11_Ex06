
import timeit
from collections import deque

SCREEN_SIZE = 6


class Board:
    def __init__(self):
        self.orders = deque(maxlen=SCREEN_SIZE)
        self.issued = 0


def make_board():
    """Tạo màn hình bếp mới với 5 đơn hàng mẫu."""
    board = Board()

    board.orders.extend([
        ("JB001", "Gà giòn 2 miếng"),
        ("JB002", "Chưa có tên món trong đề"),
        ("JB003", "Chưa có tên món trong đề"),
        ("JB004", "Gà giòn 1 miếng"),
        ("JB005", "Kem sundae")
    ])

    board.issued = 5

    return board


def add_order(board, text):
    """Thêm đơn mới, nếu đầy thì đơn cũ nhất tự rời màn hình."""
    text = text.strip() if isinstance(text, str) else ""

    if not 1 <= len(text) <= 40:
        raise ValueError("Tên món phải có từ 1 đến 40 ký tự")

    removed = board.orders[0] if len(board.orders) == SCREEN_SIZE else None

    board.issued += 1
    code = f"JB{board.issued:03d}"

    order = (code, text)
    board.orders.append(order)

    return order, removed


def finish(board, text):
    """Xóa đơn đã hoàn thành khỏi màn hình."""
    code = text.strip().upper() if isinstance(text, str) else ""

    for order in board.orders:
        if order[0] == code:
            board.orders.remove(order)
            return order

    raise ValueError(f"Đơn {code} không có trên màn hình")


def keep_last_del(n, m):
    """Giữ n phần tử gần nhất bằng cách xóa đầu list."""
    items = []

    for k in range(m):
        items.append(k)

        if len(items) > n:
            del items[0]

    return items


def keep_last_slice(n, m):
    """Giữ n phần tử gần nhất bằng cách cắt lát list."""
    items = []

    for k in range(m):
        items.append(k)
        items = items[-n:]

    return items


def keep_last_deque(n, m):
    """Giữ n phần tử gần nhất bằng deque(maxlen=n)."""
    if n <= 0:
        raise ValueError("n phải lớn hơn 0")

    items = deque(maxlen=n)

    for k in range(m):
        items.append(k)

    return items


def bench_window(sizes, m=20000):
    """Đo thời gian ba cách giữ N phần tử gần nhất."""
    results = []

    for n in sizes:
        del_time = timeit.timeit(
            lambda: keep_last_del(n, m),
            number=1
        ) * 1000

        slice_time = timeit.timeit(
            lambda: keep_last_slice(n, m),
            number=1
        ) * 1000

        deque_time = timeit.timeit(
            lambda: keep_last_deque(n, m),
            number=1
        ) * 1000

        results.append((n, del_time, slice_time, deque_time))

    return results
