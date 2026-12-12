
from man_hinh_bep import (
    make_board,
    add_order,
    finish,
    bench_window,
    SCREEN_SIZE
)

SIZES = (1000, 2000, 4000)


def show_menu():
    """Hiển thị menu chức năng."""
    print("\n===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính của màn hình bếp."""
    board = make_board()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Chức năng 1: Xem màn hình
            for code, item in board.orders:
                print(f"{code} | {item}")

            print(f"Đang hiện {len(board.orders)}/{SCREEN_SIZE} đơn")

        elif choice == "2":
            # Chức năng 2: Thêm đơn
            text = input("Món: ")

            try:
                order, removed = add_order(board, text)

                print(f"Đã thêm {order[0]}: {order[1]}.")

                if removed is not None:
                    print(f"{removed[0]} rời màn hình.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chức năng 3: Bếp làm xong đơn
            code = input("Mã đơn: ")

            try:
                order = finish(board, code)

                print(f"Đã xong {order[0]}: {order[1]}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Chức năng 4: Đo thời gian
            print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")

            results = bench_window(SIZES)

            for n, del_ms, slice_ms, deque_ms in results:
                print(
                    f"{n} | {del_ms:.1f} | "
                    f"{slice_ms:.1f} | {deque_ms:.1f}"
                )

        elif choice == "5":
            # Chức năng 5: Thoát
            print("Bếp đóng ca. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
