"""Nghiệp vụ kiểm tra mẫu in hóa đơn trên Sapo."""

PAIRS = {")": "(", "]": "[", "}": "{"}


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedStack:
    def __init__(self):
        self.head = None
        self._size = 0

    def push(self, value):
        self.head = Node(value, self.head)
        self._size += 1

    def pop(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1
        return value

    def peek(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        return self.head.value

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def check_template(text):
    stack = LinkedStack()
    in_quote = False
    quote_pos = 0

    for pos, char in enumerate(text, 1):

        if char == '"':
            if not in_quote:
                quote_pos = pos

            in_quote = not in_quote
            continue

        if in_quote:
            continue

        if char in "([{":
            stack.push((char, pos))

        elif char in PAIRS:
            if stack.is_empty():
                return f"Vị trí {pos}: dấu '{char}' không có dấu mở"

            opening, opening_pos = stack.peek()

            if opening != PAIRS[char]:
                return (
                    f"Vị trí {pos}: dấu '{char}' không khớp "
                    f"với '{opening}' ở vị trí {opening_pos}"
                )

            stack.pop()

    if in_quote:
        return f"Vị trí {quote_pos}: dấu nháy kép chưa được đóng"

    if not stack.is_empty():
        opening, pos = stack.peek()
        return f"Vị trí {pos}: dấu '{opening}' chưa được đóng"

    return None


def is_balanced(text):
    return check_template(text) is None


def clean(text):
    """Có sẵn. Kiểm tra độ dài mẫu."""
    text = text.strip()

    if not 1 <= len(text) <= 200:
        raise ValueError("Mẫu in phải có từ 1 đến 200 ký tự")

    return text


def add_template(templates, text):
    text = clean(text)
    error = check_template(text)

    if error is not None:
        raise ValueError(error)

    templates.append(text)
    return text


def make_templates():
    """Có sẵn. Các mẫu đang dùng."""
    return [
        "Khách: {ten_khach} - Đơn [ma_don]",
        "Tổng tiền: (tong_tien) đồng",
        'Ghi chú: "(không xuất hóa đơn đỏ" {ghi_chu}'
    ]