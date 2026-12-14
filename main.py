"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo."""

from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                for i, text in enumerate(templates, 1):
                    print(f"{i}. {text}")

            elif choice == "2":
                text = input("Mẫu in: ")
                add_template(templates, text)
                print("Đã thêm mẫu in.")

            elif choice == "3":
                print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
                mode = input("Chọn cách kiểm tra: ").strip()

                if mode not in ("1", "2"):
                    raise ValueError("Chọn cách kiểm tra từ 1 đến 2")

                text = clean(input("Mẫu in: "))

                if mode == "1":
                    if is_balanced(text):
                        print("Hợp lệ")
                    else:
                        print("Không hợp lệ")

                else:
                    error = check_template(text)

                    if error is None:
                        print("Hợp lệ")
                    else:
                        print(error)

            elif choice == "4":
                print("Tạm biệt!")
                break

            else:
                print("Lỗi: Chọn chức năng từ 1 đến 4")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()